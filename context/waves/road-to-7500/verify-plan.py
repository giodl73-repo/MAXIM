"""Reconcile the Road to 7,500 ledgers, source guides and rendered delivery."""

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
        content = set(links_in(body, route))
        require(any(dest == inbound for dest, _, _ in content), f"No return link to {inbound} in {route}")
        next_route = row["next_reading"].removesuffix(".md")
        require(any(dest == next_route for dest, _, _ in content), f"Next reading missing in {route}")
        backs = re.findall(r'href="#cite-call-(\d+)"', body)
        require(sorted(map(int, backs)) == list(range(1, len(links) + 1)), f"Bad citation returns in {route}")
        require("[@" not in body, f"Unrendered call in {route}")
        citation_count += len(links)
    print(f"Verified {len(deliveries)} rendered guides, inbound and browse links, "
          f"search export, and {citation_count} citation calls.")


def verify_classifications(baseline, totals, budget):
    """Separate inherited assignments from assessed depth and hypothetical moves."""
    inherited = {r["entry_path"]: r["dewey_section"] for r in baseline
                 if r.get("assignment_basis") == "module-default"}
    require(len(inherited) == 2433, "Unexpected module-default count")
    defaults = Counter(inherited.values())
    assessed = totals - defaults
    require(sum(assessed.values()) == 5067 and sum(n >= 5 for n in assessed.values()) == 458,
            "Individually assessed coverage changed")
    dependent = {s for s in totals if totals[s] >= 5 and assessed[s] < 5}
    queue = read_tsv(WAVE / "INHERITED-SECTIONS.tsv")
    require(len(dependent) == len(queue) == 42 and {r["section"] for r in queue} == dependent,
            "Incorrect list of sections depending on defaults")
    for row in queue:
        code = row["section"]
        columns = ("assigned_now", "individually_assessed", "module_defaults", "minimum_confirmations")
        require([int(row[c]) for c in columns] == [
            totals[code], assessed[code], defaults[code], 5 - assessed[code]
        ], f"Incorrect inherited coverage for {code}")
    records = read_tsv(WAVE / "EXISTING-GUIDES-TO-REVIEW.tsv")
    require(len(records) == 1020 and {r["entry_path"]: r["section"] for r in records} == {
        path: code for path, code in inherited.items() if code in dependent
    }, "Incorrect review queue")
    require(sum(int(r["minimum_confirmations"]) for r in queue) == 166, "Incorrect review total")

    current = {r["entry_path"]: r["dewey_section"] for r in baseline}
    moves = read_tsv(WAVE / "CLASSIFICATION-REVIEW.tsv")
    expected = {"216": "205", "261": "306", "650": "658", "775": "778", "785": "784", "938": "939"}
    require(len(moves) == 6 and {r["current"]: r["scenario_only"] for r in moves} == expected,
            "Review scenario differs from the six proposed changes")
    for row in moves:
        require(current.get(row["entry_path"]) == row["current"], "Review item differs from baseline")
    for mask in range(1 << len(moves)):
        scenario = totals.copy()
        for i, row in enumerate(moves):
            if mask & (1 << i):
                scenario[row["current"]] -= 1
                scenario[row["scenario_only"]] += 1
        require(sum(scenario.values()) == 7500 and sum(n >= 5 for n in scenario.values()) == 500
                and len(+scenario) == 500 + scenario["216"], f"Unexpected result for scenario {mask}")
    # The final mask selects all six changes. Only this column models that outcome.
    for row in budget:
        code = row["dewey_section"]
        require(int(row["after_six_possible_recodings"]) == scenario[code],
                f"Scenario column disagrees for {code}")
    print("Verified 458 sections with five individually assessed guides and 42 relying on defaults. "
          "Checked all 64 scenarios separately.")


def verify_reading_paths(candidates):
    by_key = {r["key"]: r for r in candidates}
    paths = read_tsv(WAVE / "READING-PATHS.tsv")
    require([r["batch"] for r in paths] == list("12345"), "Expected five ordered reading paths")
    for row in paths:
        route = row["article_keys"].split(" → ")
        bridge = row["cross_batch_keys"].split(" → ")
        for stops in (route, bridge):
            require(len(stops) >= 2 and len(set(stops)) == len(stops) and set(stops) <= by_key.keys(),
                    f"Invalid stops on path {row['batch']}")
        first = by_key[route[0]]
        inbound = first["inbound_entry"].removesuffix(".md")
        require(first["batch"] == row["batch"] and urlsplit(row["entry_url"]).path == f"/MAXIM/{inbound}/",
                f"Unexpected entrance to path {row['batch']}")
        require(row["opening"] and row["reader_task"] and row["exit_question"].endswith("?"),
                f"Incomplete reader task on path {row['batch']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, help="Write the 7,000-entry DEWEY baseline")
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
    for milestone in (5500, 6000, 6500, 7000):
        ledgers = sorted((WAVES / f"road-to-{milestone}").glob("BATCH-*-DELIVERY.tsv"))
        require(len(ledgers) == 5, f"{milestone}: expected five delivery ledgers")
        for ledger in ledgers:
            delivered = read_tsv(ledger)
            require(len(delivered) == 100, f"{ledger.name}: expected 100 entries")
            baseline.extend(delivered)
    paths = {row["entry_path"] for row in baseline}
    require(len(paths) == len(baseline) == 7000, "Baseline paths must be unique")
    require(all((ROOT / path).is_file() for path in paths), "Missing baseline file")
    before = Counter(row["dewey_section"] for row in baseline)
    require(len(before) == 465, "Expected 465 occupied baseline sections")

    budget = read_tsv(WAVE / "SECTION-BUDGET.tsv")
    require(len({row["dewey_section"] for row in budget}) == len(budget) == 140,
            "Expected 140 unique budget sections")
    additions = {}
    for row in budget:
        code = row["dewey_section"]
        count = int(row["proposed"])
        require(re.fullmatch(r"[0-9]{3}", code) and count > 0, f"Invalid allocation {row}")
        require(before[code] == int(row["at_7000"]), f"Baseline mismatch for {code}")
        require(before[code] + count == int(row["at_7500"]), f"Projection mismatch for {code}")
        additions[row["batch"], code] = count
    topics = {r["dewey_section"]: (r["module"], r["cluster"]) for r in budget}

    candidates = read_tsv(WAVE / "CANDIDATES.tsv")
    n = len(candidates)
    require(n == 500 if args.final else n in {5, 100, 200, 300, 400, 500}, "Incomplete milestone")
    expected_slots = [((i // 100) + 1, str(i % 100 + 1)) for i in range(n)]
    require([(int(r["batch"]), r["slot"]) for r in candidates] == expected_slots, "Bad slot order")
    keys = {row["key"] for row in candidates}
    titles = {title_key(row["title"]) for row in candidates}
    require(len(keys) == len(titles) == n and "" not in titles, "Repeated key or title")
    existing = {title_key(re.sub(r"^\d+-", "", Path(path).stem)) for path in paths}
    require(not titles & existing, f"Title overlaps {sorted(titles & existing)}")
    expected_keys = {f"{code}-{i + 1}" for (batch, code), size in additions.items()
                     if int(batch) <= n // 100 for i in range(size)}
    require(keys == (expected_keys if n != 5 else {f"527-{i}" for i in range(1, 6)}), "Slot set mismatch")
    allocation = Counter((row["batch"], row["dewey_section"]) for row in candidates)
    for row in candidates:
        code = row["dewey_section"]
        require(row["key"].startswith(code + "-"), f"Section mismatch for {row['key']}")
        require((Path(row["entry_path"]).parent.name, row["topic"]) == topics.get(code),
                f"Module or group changed for {row['key']}")
        require(allocation[row["batch"], code] == additions.get((row["batch"], code)), f"Budget mismatch {code}")
    by_slot = dict(zip(expected_slots, candidates))
    records = json.loads((ROOT / ".mkdocs/references.json").read_text(encoding="utf-8"))
    bibliography = {r["id"]: r.get("URL", "") for r in records}
    authors = {r["id"]: r.get("title", "") for r in records}
    require(len(records) == len(bibliography), "Duplicate bibliography identifier")
    sources = {}
    deliveries = []
    questions = set()
    new_paths = {r["entry_path"] for r in candidates}
    require(len(new_paths) == n and not new_paths & paths, "Repeated route or overlap with baseline")
    seen_slots = set()
    used = set()
    for ledger in sorted(WAVE.glob("BATCH-*-DELIVERY.tsv")):
        batch = int(ledger.name.split("-")[1])
        commissioned = read_tsv(WAVE / f"BATCH-{batch:02d}-COMMISSIONING.tsv")
        notes = {r["slot"]: r for r in commissioned}
        materials = read_tsv(WAVE / f"BATCH-{batch:02d}-SOURCES.tsv")
        evidence = {(r["key"], r["source_id"]): r for r in materials}
        require(len(evidence) == len(materials), f"Duplicate source record in batch {batch}")
        batch_rows = read_tsv(ledger)
        require(len(notes) == len(commissioned) == len(batch_rows), f"Mismatch in batch {batch}")
        claimed = set()
        for row in batch_rows:
            slot, path, code = row["slot"], row["entry_path"], row["dewey_section"]
            pair = (batch, slot)
            require(pair in by_slot and pair not in seen_slots and slot in notes, f"Invalid slot {pair}")
            seen_slots.add(pair)
            cand, note = by_slot[pair], notes[slot]
            topic, inbound, key = row["topic"], row["inbound_entry"], cand["key"]
            require(cand["entry_path"] == path and cand["dewey_section"] == code and cand["topic"] == topic,
                    f"Ledger mismatch {pair}")
            require(re.fullmatch(r"[a-z][a-z0-9-]+/[A-Z][A-Z0-9-]+\.md", path) and (ROOT / path).is_file(),
                    f"Missing or invalid path {path}")
            require(note["inbound_entry"] == cand["inbound_entry"] == inbound and inbound in paths,
                    f"Missing baseline entrance for {path}")
            question = note["reader_question"]
            require(note["key"] == key and question == cand["reader_question"] and question.endswith("?")
                    and question not in questions, f"Invalid or repeated question {key}")
            questions.add(question)
            require(note["scope"].strip() and note["locator_or_evidence_check"].strip()
                    and note["closest_entry"] in paths, f"Missing editorial context for {key}")
            title = cand["title"]
            body = (ROOT / path).read_text(encoding="utf-8")
            require(body.startswith(f"# {title}\n\n") and "\n## See also\n" in body, f"Heading mismatch {path}")
            row["next_reading"] = cand["next_reading"]
            require(row["next_reading"] in new_paths - {path}, f"Invalid next reading for {key}")
            calls = CITATION.findall(body)
            ids = [ident for ident, _ in calls]
            require(2 <= len(ids) == body.count("[@") == int(row["inline_citation_calls"]),
                    f"Missing locator or mismatched citation count in {path}")
            require(note["controlling_source"] in {bibliography.get(ident) for ident in ids},
                    f"Uncited source for {key}")
            for ident in set(ids):
                ref = evidence.get((key, ident))
                locators = list(dict.fromkeys(loc for s, loc in calls if s == ident))
                require(ref and ref["url"] == bibliography.get(ident) and urlsplit(ref["url"]).netloc
                        and ref["title"] == authors[ident] and ref["locators"] == " | ".join(locators),
                        f"Source or locator mismatch in {key} for {ident}")
                claimed.add((key, ident))
                used.add(ident)
            sources[path] = (title, calls)
            deliveries.append(row)
        require(claimed == set(evidence), f"Unused source in batch {batch}")

    require(seen_slots == set(expected_slots), "Undelivered slots")
    require({s for s in bibliography if s.startswith("r75b")} == used, "Unaccounted bibliography record")
    delivered_sections = Counter(row["dewey_section"] for row in deliveries)
    delivered_paths = set(sources)
    class_additions = Counter()
    for (_, code), count in additions.items():
        class_additions[code[0] + "00"] += count
    class_budget = read_tsv(WAVE / "CLASS-ADDITIONS.tsv")
    require(len(class_budget) == 10 and class_additions == {
        row["class"]: int(row["count"]) for row in class_budget
    }, "Class counts differ from section budget")
    totals = before + delivered_sections
    now = (len({k[:2] for k in totals}), len(totals), sum(x >= 5 for x in totals.values()))
    milestones = {5: (95, 466, 361), 100: (96, 478, 383), 200: (97, 487, 411),
                  300: (97, 493, 439), 400: (97, 498, 469), 500: (97, 501, 500)}
    require(now == milestones[n], f"Unexpected coverage at {n} new guides {now}")
    if n == 500:
        require(totals == before | Counter({r["dewey_section"]: int(r["at_7500"]) for r in budget}),
                "Missing section target")
        require([code for code in totals if totals[code] < 5] == ["216"], "Review the remaining thin section")
        verify_classifications(baseline, totals, budget)
        verify_reading_paths(candidates)
    sys.path.insert(0, str(ROOT / "tools"))
    from guide_routes import catalog_routes
    expected = {p.removesuffix(".md") for p in paths | delivered_paths}
    require(catalog_routes() == expected, "Search and browse catalog differs from the delivered paths")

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
    print(f"Verified {len(paths)} earlier and {n} new guides with {len(used)} distinct bibliography records.")
    print(f"{len(expected)} articles, {now[0]} divisions, {now[1]} occupied sections, {now[2]} with five or more.")
    if args.site:
        verify_site(args.site, args.search_entries, deliveries, sources, bibliography,
                    paths | delivered_paths if args.final else None)


if __name__ == "__main__":
    main()
