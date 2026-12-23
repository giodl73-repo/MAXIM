"""Reconcile the Road to 7,000 ledgers, source guides and rendered delivery."""

import argparse
from collections import Counter
import csv
from functools import cache
from html import unescape
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urljoin, urlsplit


WAVE = Path(__file__).resolve().parent
WAVES = WAVE.parent
ROOT = WAVES.parents[1]
CITATION = re.compile(r"\[@([\w.:-]+),\s*([^\]]+)\]")


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def title_key(title):
    plain = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", plain.lower()))


def article(site, route):
    path = site / route / "index.html"
    require(path.is_file(), f"Missing rendered guide {path}")
    html = path.read_text(encoding="utf-8")
    match = re.search(r"<article\b[^>]*>(.*?)</article>", html, re.S)
    require(match, f"No article body in {path}")
    return match[1]


def links_in(body, route):
    """Resolve relative hrefs from the content, excluding theme navigation."""
    heading = ""
    for match in re.finditer(r'<h2\b[^>]*>(.*?)</h2>|<a\b[^>]*?\bhref="([^"]*)"[^>]*>(.*?)</a>', body, re.S):
        h2, href, text = match.groups()
        if h2 is not None:
            heading = unescape(re.sub(r"<[^>]+>", "", h2.split('<a class="headerlink"')[0])).strip()
            continue
        dest = urlsplit(urljoin(f"/{route}/", unescape(href)))
        if not dest.scheme and not dest.netloc and not href.startswith("#"):
            label = unescape(re.sub(r"<[^>]+>", "", text)).strip()
            yield unquote(dest.path).strip("/"), heading, label


def verify_site(site, entries_path, deliveries, sources, bibliography, full_catalog):
    entries = json.loads(entries_path.read_text(encoding="utf-8"))
    require(len({entry["url"] for entry in entries}) == len(entries), "Repeated search URL")
    # MkDocs also indexes headings. They must not substitute for a page entry.
    pages = [entry for entry in entries if not urlsplit(entry["url"]).fragment]
    routes = {unquote(urlsplit(entry["url"]).path).rstrip("/"): entry for entry in pages}
    require(len(routes) == len(pages), "Repeated search page")
    if full_catalog:
        expected = {path.removesuffix(".md") for path in full_catalog}
        require(set(routes) == expected, f"Search differs from catalog by {len(expected ^ set(routes))} routes")

    @cache
    def page_links(route):
        return set(links_in(article(site, route), route))

    citation_count = 0
    for row in deliveries:
        path = Path(row["entry_path"])
        route = path.with_suffix("").as_posix()
        inbound = row["inbound_entry"].removesuffix(".md")
        browse = f"guides/{path.parent.name}"
        title, expected_calls = sources[row["entry_path"]]
        body = article(site, route)
        links = re.findall(r'href="#cite-ref-([^"]+)"', body)
        references = re.findall(r'id="cite-ref-([^"]+)"', body)
        require(links == [key for key, _ in expected_calls], f"Citation call mismatch in {route}")
        numbers = {key: number for number, key in enumerate(dict.fromkeys(links), 1)}
        labels = re.findall(r'<a href="#cite-ref-[^"]+">([^<]+)</a>', body)
        require([unescape(label) for label in labels] == [
            f"[{numbers[key]}, {locator}]" for key, locator in expected_calls
        ], f"Citation number or locator mismatch in {route}")
        require(Counter(references) == Counter(set(links)), f"Bad citation targets in {route}")
        items = re.findall(r'<li id="cite-ref-([^"]+)">(.*?)</li>', body, re.S)
        require(len(items) == len(references), f"Missing bibliography entry in {route}")
        for key, item in items:
            urls = {unescape(href) for href in re.findall(r'href="([^"]+)"', item)}
            require(bibliography[key] in urls, f"Missing source URL for {key} in {route}")
        require(route in routes and routes[route]["title"] == title and routes[route]["text"].strip(),
                f"Missing or incorrect search entry for {route}")
        require(any(dest == route for dest, _, _ in page_links(inbound)), f"No inbound link from {inbound} to {route}")
        require((route, row["topic"], title) in page_links(browse),
                f"Missing or mislabeled browse link for {route} under {row['topic']}")
        require(any(dest == browse for dest, _, _ in links_in(body, route)), f"No return link to {browse} from {route}")
        citation_count += len(links)
    print(f"Verified {len(deliveries)} rendered guides, inbound and browse links, "
          f"search export, and {citation_count} citation calls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, help="Write the 6,500-entry DEWEY baseline")
    parser.add_argument("--delivered-catalog", type=Path, help="Write the baseline plus delivered guides")
    parser.add_argument("--final", action="store_true",
                        help="Require all five batches and, with --site, the full search catalog")
    parser.add_argument("--site", type=Path, help="Check rendered delivery routes in this site")
    parser.add_argument("--search-entries", type=Path, help="MAXIM search export for --site")
    args = parser.parse_args()
    if bool(args.site) != bool(args.search_entries):
        parser.error("--site and --search-entries must be supplied together")

    baseline = read_tsv(WAVES / "dewey-section-audit/DEWEY-ENTRIES.tsv")
    require(len(baseline) == 5000, "Expected 5,000 audited entries")
    for milestone in (5500, 6000, 6500):
        ledgers = sorted((WAVES / f"road-to-{milestone}").glob("BATCH-*-DELIVERY.tsv"))
        require(len(ledgers) == 5, f"{milestone}: expected five delivery ledgers")
        for ledger in ledgers:
            delivered = read_tsv(ledger)
            require(len(delivered) == 100, f"{ledger.name}: expected 100 entries")
            baseline.extend(delivered)
    paths = {row["entry_path"] for row in baseline}
    require(len(paths) == len(baseline) == 6500, "Baseline paths must be unique")
    require(all((ROOT / path).is_file() for path in paths), "Missing baseline file")
    before = Counter(row["dewey_section"] for row in baseline)
    require(len(before) == 443, "Expected 443 occupied baseline sections")

    budget = read_tsv(WAVE / "SECTION-BUDGET.tsv")
    require(len({row["dewey_section"] for row in budget}) == len(budget) == 84,
            "Expected 84 unique budget sections")
    additions = {}
    for row in budget:
        code = row["dewey_section"]
        count = int(row["proposed"])
        require(re.fullmatch(r"[0-9]{3}", code) and count > 0, f"Invalid allocation {row}")
        require(before[code] == int(row["at_6500"]), f"Baseline mismatch for {code}")
        require(before[code] + count == int(row["at_7000"]), f"Projection mismatch for {code}")
        additions[row["batch"], code] = count

    candidates = read_tsv(WAVE / "CANDIDATES.tsv")
    require(len(candidates) == 500, "Expected 500 candidates")
    keys = {title_key(row["proposed_title"]) for row in candidates}
    require(len(keys) == 500 and "" not in keys, "Proposed titles must be unique")
    existing = {title_key(re.sub(r"^\d+-", "", Path(path).stem)) for path in paths}
    require(not keys & existing, f"Exact filename overlaps: {sorted(keys & existing)}")
    require(Counter((r["batch"], r["dewey_section"]) for r in candidates) == additions,
            "Candidate section counts differ from budget")
    for batch in map(str, range(1, 6)):
        slots = sorted(int(row["slot"]) for row in candidates if row["batch"] == batch)
        require(slots == list(range(1, 101)), f"Invalid slot numbering in batch {batch}")
    require(all((ROOT / row["inbound_entry"]).is_file() for row in candidates),
            "Missing candidate entry point")

    candidate_by_slot = {(int(row["batch"]), row["slot"]): row for row in candidates}
    records = json.loads((ROOT / ".mkdocs/references.json").read_text(encoding="utf-8"))
    bibliography = {r["id"]: r.get("URL", "") for r in records}
    require(len(records) == len(bibliography), "Duplicate bibliography identifier")
    sources = {}
    questions = set()
    delivered_paths = set()
    delivered_sections = Counter()
    deliveries = []
    for ledger in sorted(WAVE.glob("BATCH-*-DELIVERY.tsv")):
        batch = int(ledger.name.split("-")[1])
        commissioned = read_tsv(WAVE / f"BATCH-{batch:02d}-COMMISSIONING.tsv")
        commissioned_slots = {row["slot"]: row for row in commissioned}
        require(len(commissioned_slots) == len(commissioned), f"Duplicate question slot in batch {batch}")
        delivered_slots = set()
        batch_deliveries = read_tsv(ledger)
        if args.final:
            require(len(batch_deliveries) == 100, f"Batch {batch} is incomplete")
        for row in batch_deliveries:
            slot, path, code = row["slot"], row["entry_path"], row["dewey_section"]
            require(slot not in delivered_slots and slot in commissioned_slots,
                    f"Missing or repeated delivery slot {batch}.{slot}")
            candidate = candidate_by_slot.get((batch, slot))
            require(candidate and candidate["dewey_section"] == code,
                    f"Delivered section differs from candidate for {batch}.{slot}")
            require(path not in paths and path not in delivered_paths,
                    f"Delivered path already counted: {path}")
            require((ROOT / path).is_file() and (ROOT / row["inbound_entry"]).is_file(),
                    f"Missing delivery file or entry point for {path}")
            note = commissioned_slots[slot]
            question = note["reader_question"].strip()
            require(question.endswith("?") and question not in questions, f"Invalid or repeated question: {path}")
            questions.add(question)
            require(note["scope"].strip() and note["locator_or_evidence_check"].strip()
                    and (ROOT / note["closest_entry"]).is_file(), f"Incomplete commissioning record: {path}")
            inbound = row["inbound_entry"]
            # A guide from a previous delivery may lead into this one. Checking
            # in order makes every such chain terminate in the 6,500 baseline.
            require(note["inbound_entry"] == candidate["inbound_entry"] == inbound
                    and (inbound in paths or inbound in delivered_paths),
                    f"Inbound guide mismatch or unreachable chain for {path}")
            require(candidate["module"] == Path(path).parent.name, f"Module mismatch for {path}")
            if args.final:
                require(candidate["disposition"] == "verified locally", f"Pending candidate: {path}")
            body = (ROOT / path).read_text(encoding="utf-8")
            title = candidate["proposed_title"]
            require(body.startswith(f"# {title}\n"), f"Source title differs for {path}")
            calls = [
                (key, re.sub(r"[ \t]*\n[ \t]*", " ", locator))
                for key, locator in CITATION.findall(body) if locator.strip()
            ]
            ids = [key for key, _ in calls]
            require(0 < len(ids) == body.count("[@") == int(row["inline_citation_calls"]),
                    f"Missing locator or mismatched citation count: {path}")
            require(all(urlsplit(bibliography.get(key, "")).netloc for key in ids),
                    f"Unresolved source in {path}")
            require(note["controlling_source"] in {bibliography[key] for key in ids},
                    f"Controlling source is not cited in {path}")
            sources[path] = (title, calls)
            delivered_slots.add(slot)
            delivered_paths.add(path)
            delivered_sections[code] += 1
        deliveries.extend(batch_deliveries)
        require(delivered_slots == commissioned_slots.keys(),
                f"Batch {batch} commissioning and delivery slots differ")

    class_additions = Counter()
    for (_, code), count in additions.items():
        class_additions[code[0] + "00"] += count
    class_budget = read_tsv(WAVE / "CLASS-ADDITIONS.tsv")
    require(len(class_budget) == 10 and class_additions == {
        row["class"]: int(row["count"]) for row in class_budget
    }, "Class counts differ from section budget")
    projected = len(set(before) | {code for _, code in additions})
    require(projected == 465, f"Expected 465 occupied sections, got {projected}")

    if args.final:
        require(len(deliveries) == 500 and len(paths | delivered_paths) == 7000,
                "Exactly 500 new guides and 7,000 unique paths are required")
        require(before + delivered_sections == before | Counter({
            row["dewey_section"]: int(row["at_7000"]) for row in budget
        }), "Delivered totals differ from the section budget")
        sys.path.insert(0, str(ROOT / "tools"))
        from guide_routes import catalog_routes
        expected = {p.removesuffix(".md") for p in paths | delivered_paths}
        require(catalog_routes() == expected, "Search and browse catalog differs from the 7,000 paths")

    for destination, rows in ((args.catalog, baseline), (args.delivered_catalog, baseline + deliveries)):
        if not destination:
            continue
        with destination.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(["dewey_section", "dewey_division", "dewey_class",
                             "entry_path", "assignment_basis"])
            for row in rows:
                code = row["dewey_section"]
                writer.writerow([code, code[:2] + "0", code[0] + "00",
                                 row["entry_path"], row.get("assignment_basis", "entry-assessed")])
    print("Verified 6,500 baseline paths, 500 candidates, five batches, and ten class totals.")
    print(f"Occupied sections: {len(before)} at baseline, {projected} projected.")
    print(f"Local delivery: {len(delivered_paths)} new routes, "
          f"{len(paths) + len(delivered_paths)} total, "
          f"{len(set(before) | set(delivered_sections))} occupied sections.")
    if args.site:
        verify_site(args.site, args.search_entries, deliveries, sources, bibliography,
                    paths | delivered_paths if args.final else None)


if __name__ == "__main__":
    main()
