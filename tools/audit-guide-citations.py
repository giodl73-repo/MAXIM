"""Report rendered citation coverage for a built MAXIM site."""
import argparse
import csv
import gzip
import json
from pathlib import Path
from collections import Counter
import re
from urllib.parse import unquote, urljoin, urlsplit

from guide_routes import catalog_routes, guide_module


CITATION_LINK = re.compile(r'<a href="#(cite-ref-[^"]+)">')
CITATION_CALL = re.compile(r'<span id="(cite-call-[^"]+)">' + CITATION_LINK.pattern)
REFERENCE_ENTRY = re.compile(r'<li id="(cite-ref-[^"]+)">(.*?)</li>', re.DOTALL)
RETURN_LINK = re.compile(r'<a\b[^>]*\shref="#(cite-call-[^"]+)"')
LEGACY_HEADING = re.compile(
    r'<h[1-6]\b[^>]*?\s+id="((?:bibliography|(?:primary-|secondary-)?sources|references|'
    r'(?:references(?:-and)?-)?further-reading(?:-[a-z0-9-]+)?|'
    r'recommended-reading(?:-[a-z0-9-]+)?)(?:_\d+)?)"',
    re.IGNORECASE,
)


def article_links(site, route):
    html = (site / route / "index.html").read_text(encoding="utf-8")
    article = html.split("<article ", 1)[1].split("</article>", 1)[0]
    return {
        unquote(urlsplit(urljoin("/" + route, href)).path).lstrip("/")
        for href in re.findall(r'<a\b[^>]*\shref="([^"]+)"', article)
        if not href.startswith(("#", "//")) and not urlsplit(href).scheme
    }


def verify_directory(site, report):
    home = (site / "index.html").read_text(encoding="utf-8")
    if 'href="guides/"' not in home:
        raise ValueError("The rendered home page lacks a Guides link")
    modules = {
        route for route in article_links(site, "guides/modules/")
        if re.fullmatch(r"guides/[a-z][a-z0-9-]*/", route)
    }
    directory = article_links(site, "guides/")
    if "guides/modules/" not in directory:
        raise ValueError("The guide directory lacks a link to the A–Z module list")
    areas = {route for route in directory if route.startswith("guides/areas/")}
    if len(areas) != 13 or "cards/0/" not in directory:
        raise ValueError("The rendered directory must link to 13 areas and Read This First")
    subjects = []
    for area in sorted(areas):
        links = {route for route in article_links(site, area) if route.startswith("cards/")}
        if len(links) != 4:
            raise ValueError(f"Expected four subjects in {area}, found {len(links)}")
        subjects.extend(links)
    if len(set(subjects)) != 52 or "cards/0/" in subjects:
        raise ValueError("The rendered areas must link to 52 distinct subjects")
    placements = Counter(
        route for subject in [*subjects, "cards/0/"] for route in article_links(site, subject)
        if re.fullmatch(r"guides/[a-z][a-z0-9-]*/", route)
    )
    if placements != Counter(modules):
        raise ValueError("The rendered subjects must link to every module exactly once")
    linked = {
        link for route in modules for link in article_links(site, route)
        if guide_module(link) is not None
    }
    expected = {guide["route"] for guide in report["articles"]}
    missing = expected - linked
    extra = linked - expected
    if missing or extra:
        raise ValueError(
            f"Guide directory mismatch: {len(missing)} missing {sorted(missing)[:5]}, "
            f"{len(extra)} extra {sorted(extra)[:5]}"
        )
    if report["indexed_guides"] != report["guides"]:
        missing_pages = [
            guide["route"] for guide in report["articles"] if not guide["indexed"]
        ]
        raise ValueError(
            f"{len(missing_pages)} guide pages are absent from the MkDocs search index: "
            f"{missing_pages[:5]}"
        )
    report["directory_modules"] = len(modules)
    report["directory_guides"] = len(linked)
    report["directory_areas"] = len(areas)
    report["directory_subjects"] = len(subjects)


def verify_explore(site, report):
    with gzip.open(site / "explore/index.json.gz", "rt", encoding="utf-8") as handle:
        entries = json.load(handle)["entries"]
    expected = {guide["route"] for guide in report["articles"]}
    routes = set()
    for entry in entries:
        location = entry["url"]
        url = urlsplit(location)
        route = unquote(url.path)
        if guide_module(location) is None or url.query or route not in expected:
            raise ValueError(f"Explore entry does not target a rendered guide: {location}")
        if not url.fragment:
            routes.add(route)
    if missing := expected - routes:
        raise ValueError(f"{len(missing)} guides lack an Explore page entry: {sorted(missing)[:5]}")
    report["explore_entries"] = len(entries)
    report["explore_guides"] = len(routes)


def audit(site):
    index = json.loads((site / "search/search_index.json").read_text(encoding="utf-8"))
    indexed = set()
    for doc in index["docs"]:
        location = doc["location"]
        url = urlsplit(location)
        if not url.fragment and guide_module(location) is not None:
            indexed.add(unquote(url.path))
    guides = []
    for file in sorted(site.glob("*/*/index.html")):
        route = file.parent.relative_to(site).as_posix() + "/"
        module = guide_module(route)
        if module is None:
            continue
        html = file.read_text(encoding="utf-8")
        links = CITATION_LINK.findall(html)
        references = REFERENCE_ENTRY.findall(html)
        entries = [entry for entry, _ in references]
        source_anchors = list(dict.fromkeys(LEGACY_HEADING.findall(html))) if not entries else []
        if set(links) != set(entries) or len(entries) != len(set(entries)):
            raise ValueError(f"Unmatched or duplicate rendered citation entries: {route}")
        calls = CITATION_CALL.findall(html)
        returns = [
            (call, entry)
            for entry, body in references
            for call in RETURN_LINK.findall(body)
        ]
        if (
            len(calls) != len(links)
            or len({call for call, _ in calls}) != len(calls)
            or Counter(calls) != Counter(returns)
        ):
            raise ValueError(f"Unmatched, misplaced, or duplicate citation returns: {route}")
        guides.append({
            "route": route,
            "module": module,
            "indexed": route in indexed,
            "inline_citations": len(links),
            "bibliography_entries": len(entries),
            "legacy_source_heading": bool(source_anchors) if not entries else None,
            "legacy_source_anchors": source_anchors,
        })
    if not guides:
        raise ValueError(f"No rendered numbered guides found in {site}")
    cited = sum(guide["inline_citations"] > 0 for guide in guides)
    return {
        "guides": len(guides),
        "indexed_guides": sum(guide["indexed"] for guide in guides),
        "guides_with_inline_citations": cited,
        "guides_without_inline_citations": len(guides) - cited,
        "uncited_guides_with_legacy_source_heading": sum(
            guide["legacy_source_heading"] is True for guide in guides
        ),
        "articles": guides,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    parser.add_argument(
        "--source-queue", type=Path, help="Write TSV of guides awaiting inline citations"
    )
    parser.add_argument("--baseline", type=Path, help="Frozen route inventory in TSV format")
    parser.add_argument("--verify-directory", action="store_true")
    parser.add_argument("--verify-explore", action="store_true",
                        help="Verify the compressed Explore index against rendered guide routes")
    parser.add_argument("--require-citations", action="store_true",
                        help="Fail if any rendered numbered guide lacks an inline citation")
    args = parser.parse_args()
    report = audit(args.site)
    if args.verify_directory:
        indexed_routes = {row["route"].rstrip("/") for row in report["articles"] if row["indexed"]}
        missing = sorted(catalog_routes() - indexed_routes)
        if missing:
            raise ValueError(f"{len(missing)} catalog articles missing from the rendered search index: {missing[:10]}")
        verify_directory(args.site, report)
    if args.verify_explore:
        verify_explore(args.site, report)
    if args.baseline:
        with args.baseline.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        baseline = {row["route"]: int(row["inline_citations"]) for row in rows}
        if not baseline or len(baseline) != len(rows):
            raise ValueError(f"Empty or duplicate routes in baseline: {args.baseline}")
        current = {row["route"]: row["inline_citations"] for row in report["articles"]}
        common = baseline.keys() & current.keys()
        report["since_baseline"] = {
            "added_routes": sorted(current.keys() - baseline.keys()),
            "retired_routes": sorted(baseline.keys() - current.keys()),
            "newly_cited_routes": sorted(route for route in common if not baseline[route] and current[route]),
            "routes_that_lost_citations": sorted(route for route in common if baseline[route] and not current[route]),
        }
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.source_queue:
        with args.source_queue.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(("module", "route", "source_sections"))
            for guide in report["articles"]:
                if guide["inline_citations"]:
                    continue
                links = " ".join(
                    f'{guide["route"]}#{anchor}' for anchor in guide["legacy_source_anchors"]
                )
                writer.writerow((guide["module"], guide["route"], links))
    print(json.dumps({key: value for key, value in report.items() if key != "articles"}))
    if args.require_citations and report["guides_without_inline_citations"]:
        raise SystemExit(
            f'{report["guides_without_inline_citations"]} rendered guides lack inline citations'
        )


if __name__ == "__main__":
    main()
