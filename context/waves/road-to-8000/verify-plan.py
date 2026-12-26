"""Verify MAXIM's first 500 additions on the road from 7,500 to 10,000."""

import argparse
from collections import Counter
import csv
from functools import cache
import hashlib
import io
import json
from pathlib import Path
import posixpath
import re
import runpy
import sys
from urllib.parse import urlsplit


WAVE = Path(__file__).resolve().parent
WAVES = WAVE.parent
ROOT = WAVES.parents[1]
PLAN = WAVES / "road-to-10000"
PRIOR = WAVES / "road-to-7500"
# Reuse the same Markdown and rendered citation contract as the preceding wave.
checks = runpy.run_path(str(PRIOR / "verify-plan.py"))
CITATION = checks["CITATION"]
read = checks["read_tsv"]
require = checks["require"]
title_key = checks["title_key"]

BATCHES = range(1, 6)
CLASSES = [f"{i}00" for i in range(10)]
CLASS_PLAN = [20, 10, 16, 60, 13, 13, 70, 55, 23, 220]
FIRST_PLAN = [16, 7, 3, 10, 3, 2, 12, 20, 4, 23]
FIRST_OPENINGS = set("080 081 084 133 752 753 754 964".split())
BASELINE_SHA256 = "d10be71f551bcbc8e1f96bc56aed764e303154b9bc3a1c92c781d02b0a434d13"


def catalog(rows):
    output = io.StringIO(newline="")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(["dewey_section", "dewey_division", "dewey_class", "entry_path", "assignment_basis"])
    for row in rows:
        code = row["dewey_section"]
        writer.writerow([code, code[:2] + "0", code[0] + "00",
                         row["entry_path"], row.get("assignment_basis", "entry-assessed")])
    return output.getvalue().encode("utf-8")


def baseline():
    rows = read(WAVES / "dewey-section-audit/DEWEY-ENTRIES.tsv")
    for end in range(5500, 8000, 500):
        for b in BATCHES:
            rows.extend(read(WAVES / f"road-to-{end}/BATCH-{b:02}-DELIVERY.tsv"))
    require(hashlib.sha256(catalog(rows)).hexdigest() == BASELINE_SHA256,
            "The 7,500-guide catalog differs from the verified baseline")
    require(len({r["entry_path"] for r in rows}) == len(rows) == 7500, "Duplicate baseline path")
    return rows


def distribution(rows, width):
    return Counter(r["dewey_section"][:width].ljust(3, "0") for r in rows)


def verify_sections(old, new):
    before = distribution(old, 3)
    inherited = distribution([r for r in old if r.get("assignment_basis") == "module-default"], 3)
    assessed = before - inherited
    additions = distribution(new, 3)
    total = before + additions
    depth = assessed + additions
    budgets = read(WAVE / "SECTION-BUDGET.tsv")
    require([r["dewey_section"] for r in budgets] == sorted(additions), "Section ledger differs from delivery")
    batches = [[r for r in new if r["batch"] == str(b)] for b in BATCHES]
    sizes = [distribution(group, 3) for group in batches]
    for row in budgets:
        code = row["dewey_section"]
        expected = [before[code], assessed[code], *(s[code] for s in sizes),
                    additions[code], total[code], depth[code]]
        fields = ["at_7500", "assessed_at_7500", *(f"batch_{b:02}" for b in BATCHES),
                  "added", "at_8000", "assessed_at_8000"]
        require([int(row[f]) for f in fields] == expected, f"Section budget mismatch in {code}")
        if not before[code]:
            require(additions[code] == 5 and row["priority"] == "Opening", f"Incomplete opening in {code}")
    for b, size in enumerate(sizes, 1):
        opened = {s: n for s, n in size.items() if not before[s]}
        require(len(opened) == 8 and set(opened.values()) == {5}, f"Batch {b} has a split opening")
        if b == 1:
            require(set(opened) == FIRST_OPENINGS, "Batch 1 openings changed")
    require(len(total) == 541 and [s for s in total if total[s] < 5] == ["216"] and total["216"] == 1,
            "Check the 216 review case and section totals")
    require(sum(depth.values()) == 5567 and sum(n >= 5 for n in depth.values()) == 510,
            "Unexpected individually assessed coverage")
    classes = read(WAVE / "CLASS-ADDITIONS.tsv")
    require([r["class"] for r in classes] == CLASSES and [int(r["count"]) for r in classes] == CLASS_PLAN,
            "Incorrect class plan")
    require(distribution(new, 1) == dict(zip(CLASSES, CLASS_PLAN))
            and distribution(batches[0], 1) == dict(zip(CLASSES, FIRST_PLAN)), "Class delivery mismatch")
    verify_divisions(old, batches, assessed, depth)
    verify_review(old, total, inherited, depth)
    return before


def verify_divisions(old, batches, assessed, depth):
    target = read(PLAN / "WAVE-01-DIVISION-BUDGET.tsv")
    plan = read(PLAN / "DIVISION-BUDGET.tsv")
    actual = read(WAVE / "DIVISIONS.tsv")
    for group in (target, plan, actual):
        require([r["division"] for r in group] == [f"{n:02}0" for n in range(100)],
                "Expected 100 distinct, ordered division rows")
    before = distribution(old, 2)
    sizes = [distribution(group, 2) for group in batches]
    for t, p, a in zip(target, plan, actual):
        d = a["division"]
        delivered = [size[d] for size in sizes]
        later = int(t["later_waves"])
        n = sum(delivered)
        start = before[d]
        old_depth, new_depth = (sum(v >= 5 for k, v in data.items() if k.startswith(d[:2]))
                                for data in (assessed, depth))
        require(start == int(p["guides_at_7500"]) and int(p["sections_with_five_assessed_at_7500"]) == old_depth
                and int(t["wave_01_total"]) == n and int(t["batch_01"]) == delivered[0]
                and int(t["batches_02_to_05"]) == sum(delivered[1:]) and later >= 0
                and n + later == int(p["proposed_additions"])
                and start + n + later == int(p["projected_guides_at_10000"]), f"Division plan mismatch {d}")
        fields = ["at_7500", *(f"batch_{b:02}" for b in BATCHES), "added", "at_8000",
                  "five_assessed_before", "five_assessed_now", "remaining", "at_10000"]
        require([int(a[f]) for f in fields] ==
                [start, *delivered, n, start + n, old_depth, new_depth, later, start + n + later],
                f"Division report mismatch {d}")
    require(len(before + sum(sizes, Counter())) == 99, "Unexpected occupied division count")
    require(sum(int(r["later_waves"]) for r in target) == 2000 and
            sum(int(r["later_waves"]) for r in target if r["division"][0] == "9") == 980,
            "Later-wave budget mismatch")


def verify_review(old, total, inherited, depth):
    review = read(WAVE / "INHERITED-SECTIONS.tsv")
    prior = read(PRIOR / "INHERITED-SECTIONS.tsv")
    require(len(prior) == len(review) == 42 and
            sorted(r["section"] for r in prior) == [r["section"] for r in review], "Lost a review case")
    for row in review:
        s = row["section"]
        require([int(row[f]) for f in ("assigned_now", "individually_assessed", "module_defaults",
                                       "minimum_confirmations")] ==
                [total[s], depth[s], inherited[s], max(0, 5 - depth[s])], f"Incorrect inherited counts for {s}")
    require(sum(int(r["minimum_confirmations"]) for r in review) == 123, "Review queue mismatch")
    current = {r["entry_path"]: r["dewey_section"] for r in old}
    moves = read(PRIOR / "CLASSIFICATION-REVIEW.tsv")
    require(len(moves) == 6 and {r["current"]: r["scenario_only"] for r in moves} ==
            {"216": "205", "261": "306", "650": "658", "775": "778", "785": "784", "938": "939"},
            "Unrecognized classification proposals")
    for r in moves:
        require(current.get(r["entry_path"]) == r["current"], "A disputed record moved")
    for mask in range(64):
        scenario = total.copy()
        for i, row in enumerate(moves):
            if mask & (1 << i):
                scenario[row["current"]] -= 1
                scenario[row["scenario_only"]] += 1
        require(sum(scenario.values()) == 8000 and sum(n >= 5 for n in scenario.values()) == 540
                and len(+scenario) == 540 + scenario["216"], f"Unexpected classification scenario {mask}")


def verify_reading_paths(rows, before, site):
    by_key = {r["key"]: r for r in rows}
    main = read(WAVE / "READING-PATHS.tsv")
    short = read(WAVE / "SHORT-PATHS.tsv")
    bridges = read(WAVE / "HISTORY-CONNECTIONS.tsv")
    edges = set()

    def follow(keys, name):
        require(len(keys) >= 2 and len(set(keys)) == len(keys) and set(keys) <= by_key.keys(),
                f"Missing or repeated stop in {name}")
        edges.update(zip(keys, keys[1:]))

    require([r["batch"] for r in main] == list("12345"), "Expected one main path per batch")
    for row in main:
        keys = row["article_keys"].split(" → ")
        exit_keys = row["cross_batch_keys"].split(" → ")
        follow(keys + exit_keys, row["theme"])
        first = by_key[keys[0]]
        require(all(by_key[k]["batch"] == row["batch"] for k in keys)
                and any(by_key[k]["batch"] != row["batch"] for k in exit_keys)
                and urlsplit(row["entry_url"]).path == f"/MAXIM/{first['inbound_entry'][:-3]}/"
                and row["opening"] and row["reader_task"] and row["exit_question"].endswith("?")
                and row["hand_off"], f"Invalid path for batch {row['batch']}")

    require([r["route"] for r in short] == [str(i) for i in range(1, 25)], "Expected 24 short paths")
    stops = {}
    for row in short:
        keys = row["article_keys"].split(" → ")
        follow(keys, row["theme"])
        require(len(keys) == 5 and not stops.keys() & set(keys) and row["reader_task"],
                f"Invalid short path {row['route']}")
        stops.update({k: row["route"] for k in keys})

    require({r["division"] for r in bridges} == {f"9{i}0" for i in range(1, 10)},
            "Connect a historical method to every other 900 division")
    for row in bridges:
        a, b = row["method"], row["example"]
        require(a.startswith("90") and b[:2] + "0" == row["division"] and row["reader_task"],
                f"Bad history connection {a} and {b}")
        follow([a, b], row["division"])
        edges.add((b, a))

    purposes = read(WAVE / "PURPOSES.tsv")
    for r, p in zip(rows, purposes, strict=True):
        key = r["key"]
        purpose = ("breadth" if not before[r["dewey_section"]] else "route" if key in stops else "depth")
        require(all(p[c] == r[c] for c in ("batch", "slot", "key"))
                and p["purpose"] == purpose and p["short_path"] == stops.get(key, "—"),
                f"Unexpected purpose or route in {key}")
    for batch in BATCHES:
        group = [r for r in purposes if r["batch"] == str(batch)]
        routes = 20 if batch == 1 else 25
        require(Counter(r["purpose"] for r in group) == dict(breadth=40, depth=60 - routes, route=routes),
                f"Purpose totals differ for batch {batch}")
        if batch == 1:
            require(Counter(r["key"][0] for r in group if r["purpose"] == "route") ==
                    Counter(dict(zip("0123456789", [1, 1, 1, 4, 1, 0, 4, 2, 1, 5]))),
                    "First batch route allocation changed")

    @cache
    def rendered(path):
        route = path.removesuffix(".md")
        article = checks["article"](site, route)
        return {dest for dest, _, _ in checks["links_in"](article, route)}

    for a, b in sorted(edges):
        origin = by_key[a]["entry_path"]
        target = by_key[b]["entry_path"]
        require(has_link(origin, target), f"Missing path step {a} to {b}")
        if site:
            require(target[:-3] in rendered(origin), f"Unrendered path step {a} to {b}")
    print(f"Checked five main paths, 24 short paths and {len(bridges)} two-way history connections.")


@cache
def text(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def has_link(source, destination):
    relative = posixpath.relpath(destination, posixpath.dirname(source))
    return f"]({relative})" in text(source)


def verify_delivery(old, rows):
    old_paths = {r["entry_path"] for r in old}
    new_paths = {r["entry_path"] for r in rows}
    require(len(new_paths) == len(rows) == 500 and new_paths.isdisjoint(old_paths), "Repeated guide path")
    require([r["dewey_section"] for r in rows[:5]] == ["081"] * 5, "Harvard Classics pilot changed")
    titles = {title_key(r["title"]) for r in rows}
    require(len(titles) == 500 and "" not in titles, "Repeated new title")
    for path in old_paths:
        match = re.search(r"^# (.+)$", text(path), re.M)
        require(match and title_key(match[1]) not in titles, f"Missing heading or duplicate title in {path}")

    all_refs = json.loads(text(".mkdocs/references.json"))
    refs = {item["id"]: item for item in all_refs}
    require(len(refs) == len(all_refs), "Duplicate reference ID")
    sources, used, questions, serials = {}, set(), set(), Counter()
    expected_ledgers = {f"BATCH-{b:02}-{kind}.tsv" for b in BATCHES
                        for kind in ("COMMISSIONING", "SOURCES", "DELIVERY")}
    require({p.name for p in WAVE.glob("BATCH-*.tsv")} == expected_ledgers, "Unexpected batch ledgers")
    for b in BATCHES:
        notes = read(WAVE / f"BATCH-{b:02}-COMMISSIONING.tsv")
        materials = read(WAVE / f"BATCH-{b:02}-SOURCES.tsv")
        delivery = read(WAVE / f"BATCH-{b:02}-DELIVERY.tsv")
        evidence = {(r["key"], r["source_id"]): r for r in materials}
        require(len(notes) == len(delivery) == 100 and len(evidence) == len(materials),
                f"Expected 100 commissions and unique evidence in batch {b}")
        claimed = set()
        for i, (note, item) in enumerate(zip(notes, delivery), 1):
            r = rows[100 * (b - 1) + i - 1]
            key, code, path = r["key"], r["dewey_section"], r["entry_path"]
            serials[code] += 1
            require(r["batch"] == str(b) and str(i) == note["slot"] == r["slot"] == item["slot"]
                    and key == note["key"] == f"{code}-{serials[code]}" and re.fullmatch(r"[0-9]{3}", code),
                    f"Bad key or slot in batch {b} at {i}")
            require(all(r[c] == item[c] for c in ("entry_path", "inbound_entry", "dewey_section", "topic"))
                    and re.fullmatch(r"[a-z][a-z0-9-]+/[A-Z][A-Z0-9-]+\.md", path),
                    f"Guide identity mismatch at {key}")
            entry, after = r["inbound_entry"], r["next_reading"]
            question = r["reader_question"]
            require(entry == note["inbound_entry"] and {entry, note["closest_entry"], r["screening_match"]} <= old_paths
                    and after != path and after in new_paths and note["scope"] and note["locator_or_evidence_check"]
                    and r["proposed_title"] and (r["proposed_title"] == r["title"] or r["scope_change"])
                    and question == note["reader_question"] and question.endswith("?") and question not in questions,
                    f"Missing commission or duplicate reader question in {key}")
            questions.add(question)
            body = text(path)
            require(body.startswith(f"# {r['title']}\n\n") and body.count("\n## See also\n") == 1
                    and "\n## " in body.partition("\n## See also\n")[0], f"Bad structure in {path}")
            require(has_link(entry, path) and question in text(entry) and f"## {r['topic']}\n" in text(entry)
                    and has_link(path, entry) and has_link(path, after), f"Missing entrance or return for {key}")
            calls = CITATION.findall(body)
            ids = {identifier for identifier, _ in calls}
            require(len(calls) >= 2 and len(calls) == body.count("[@") == int(item["inline_citation_calls"])
                    and ids <= refs.keys() and all(locator.strip() for _, locator in calls),
                    f"Bad citations in {path}")
            for identifier in ids:
                pair = (key, identifier)
                ref = refs[identifier]
                source = evidence.get(pair)
                locators = " | ".join(dict.fromkeys(loc for ident, loc in calls if ident == identifier))
                require(source and source["locators"] == locators and source["title"] == ref["title"]
                        and source["url"] == ref["URL"] and urlsplit(ref["URL"]).netloc
                        and urlsplit(ref["URL"]).scheme in {"http", "https"}, f"Source mismatch at {pair}")
                claimed.add(pair)
            require(any(refs[ident]["URL"] == note["controlling_source"]
                        and evidence[key, ident]["locators"] == note["locator_or_evidence_check"] for ident in ids),
                    f"Controlling source mismatch at {key}")
            used.update(ids)
            sources[path] = r["title"], calls
        require(claimed == evidence.keys(), f"Unclaimed references in batch {b}")
    require({k for k in refs if k.startswith("r80b")} == {k for k in used if k.startswith("r80b")},
            "Unused Wave 1 reference")
    print(f"Verified 500 guides with {sum(len(calls) for _, calls in sources.values())} citation calls "
          f"and {len(used)} distinct references.")
    return sources, {k: refs[k]["URL"] for k in used}


def verify_source_review(rows, sources, bibliography):
    reviewed = read(WAVE / "SOURCE-REVIEW.tsv")
    guides = {r["key"]: r["entry_path"] for r in rows}
    require(len(reviewed) == len({r["source_id"] for r in reviewed}) == 40, "Source follow-up count")
    counts = Counter()
    for row in reviewed:
        identifier, key = row["source_id"], row["article_keys"]
        anchor, check = row["cited_url"], row["checked_url"]
        require(key in guides and bibliography.get(identifier) == anchor
                and identifier in {s for s, _ in sources[guides[key]][1]}, f"Source review mismatch for {key}")
        require(urlsplit(check).scheme == "https" and urlsplit(check).hostname and row["evidence"].strip()
                and bool(row["alternate_label"]) == (check != anchor), f"Invalid review record for {key}")
        counts[row["access"]] += 1
    require(counts == {"publisher-text": 25, "publisher-pdf": 2, "institutional-copy": 9,
                       "licensed-copy": 1, "attributed-reprint": 1, "indexed": 2}
            and sum(bool(row["alternate_label"]) for row in reviewed) == 20, "Evidence status discrepancy")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--final", action="store_true", help="Require exact agreement with the live catalog")
    parser.add_argument("--catalog", type=Path, help="Export the 7,500 earlier assignments")
    parser.add_argument("--delivered-catalog", type=Path, help="Export all 8,000 assignments")
    parser.add_argument("--site", type=Path, help="Check the rendered site, including every reading path")
    parser.add_argument("--search-entries", type=Path, help="Full export from tools/build-search.py")
    args = parser.parse_args()
    if bool(args.site) != bool(args.search_entries):
        parser.error("Supply both --site and --search-entries")
    earlier = baseline()
    new = read(WAVE / "CANDIDATES.tsv")
    sources, bibliography = verify_delivery(earlier, new)
    verify_source_review(new, sources, bibliography)
    before = verify_sections(earlier, new)
    verify_reading_paths(new, before, args.site)
    full = earlier + new
    paths = {r["entry_path"] for r in full}
    if args.final:
        sys.path.insert(0, str(ROOT / "tools"))
        from guide_routes import catalog_routes
        require({p.removesuffix(".md") for p in paths} == catalog_routes(), "Catalog differs from browse/search")
    if args.site:
        checks["verify_site"](args.site, args.search_entries, new, sources, bibliography,
                              paths if args.final else None)
    for output, rows in ((args.catalog, earlier), (args.delivered_catalog, full)):
        if output:
            output.write_bytes(catalog(rows))
    print("8,000 guides in 99 divisions and 541 sections. 540 have five guides, 510 have five assessed.")
    print("All 100 division budgets, 42 inherited cases and 64 classification scenarios checked.")


if __name__ == "__main__":
    main()
