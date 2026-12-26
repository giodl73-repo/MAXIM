"""Check MAXIM's Markdown and delivery records from 8,000 to 10,000."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import posixpath
import re
import runpy
import sys
from urllib.parse import urlsplit


WAVE = Path(__file__).resolve().parent
PRIOR = WAVE.parent / "road-to-8000"
ROOT = WAVE.parents[2]
previous = runpy.run_path(str(PRIOR / "verify-plan.py"))
read = previous["read"]
require = previous["require"]
distribution = previous["distribution"]
CITATION = previous["CITATION"]
title_key = previous["title_key"]
BASELINE_SHA256 = "0bef998c21a1263d5c0e0a628169586712b4d876518e94ac5c1c7d4252f13087"
BATCHES = range(1, 21)
CLASSES = [f"{c}00" for c in range(10)]
# Rows are Waves 2–5 of DIVISION-PROPOSAL.md. Columns run from 000 through 900.
CLASS_ADDITIONS = (
    (12, 13, 20, 60, 15, 13, 65, 54, 18, 230),
    (10, 13, 20, 60, 15, 13, 64, 48, 17, 240),
    (9, 12, 18, 60, 14, 13, 68, 39, 17, 250),
    (9, 12, 16, 60, 13, 13, 53, 54, 10, 260),
)
PURPOSES = ("breadth", "depth", "route")
PURPOSE_ADDITIONS = ((100, 285, 115), (125, 255, 120), (125, 255, 120), (100, 275, 125))


def baseline():
    rows = previous["baseline"]()
    for b in previous["BATCHES"]:
        rows.extend(read(PRIOR / f"BATCH-{b:02}-DELIVERY.tsv"))
    require(len({r["entry_path"] for r in rows}) == len(rows) == 8000, "Bad 8,000 inventory")
    require(hashlib.sha256(previous["catalog"](rows)).hexdigest() == BASELINE_SHA256,
            "The earlier catalog or its classifications have changed")
    return rows


def delivery():
    expected = {f"BATCH-{b:02}-DELIVERY.tsv" for b in BATCHES}
    require({p.name for p in WAVE.glob("BATCH-*-DELIVERY.tsv")} == expected, "Unexpected batches")
    rows = []
    for b in BATCHES:
        items = read(WAVE / f"BATCH-{b:02}-DELIVERY.tsv")
        require([r["slot"] for r in items] == [str(i) for i in range(1, 101)],
                f"Expected slots 1–100 in batch {b}")
        for r in items:
            require(re.fullmatch(r"[0-9]{3}", r["dewey_section"]) and r["dewey_section"] != "216"
                    and re.fullmatch(r"[a-z][a-z0-9-]+/[A-Z][A-Z0-9-]+\.md", r["entry_path"]),
                    f"Invalid guide in batch {b}, slot {r['slot']}")
            rows.append(dict(r, batch=b))
    return rows


def verify_divisions(before, waves):
    plan = read(WAVE / "DIVISION-BUDGET.tsv")
    measured = read(WAVE / "DIVISIONS.tsv")
    earlier = {r["division"]: r for r in read(PRIOR / "DIVISIONS.tsv")}
    codes = [f"{i:02}0" for i in range(100)]
    require([r["division"] for r in plan] == [r["division"] for r in measured] == codes,
            "Expected all 100 divisions in order")
    at_8000 = distribution(before, 2)
    increases = [distribution(wave, 2) for wave in waves]
    for p, m in zip(plan, measured):
        d = p["division"]
        base = int(p["guides_at_7500"])
        first = int(earlier[d]["added"])
        actual = [c[d] for c in increases]
        final = at_8000[d] + sum(actual)
        fields = ("at_7500", "wave_1", "at_8000", "wave_2", "wave_3", "wave_4", "wave_5", "at_10000")
        require([int(m[k]) for k in fields] == [base, first, at_8000[d], *actual, final]
                and base + first == at_8000[d] and sum(actual) == int(earlier[d]["remaining"])
                and first + sum(actual) == int(p["proposed_additions"])
                and final == int(p["projected_guides_at_10000"]), f"Division {d} differs from the budget")


def verify_mix(before, rows):
    waves = [rows[i:i+500] for i in range(0, len(rows), 500)]
    verify_divisions(before, waves)
    counts = distribution(before, 3)
    defaults = distribution([r for r in before if r.get("assignment_basis") == "module-default"], 3)
    total = len(before)
    history = distribution(before, 1)["900"]
    for w, wave in enumerate(waves):
        require(distribution(wave, 1) == dict(zip(CLASSES, CLASS_ADDITIONS[w])),
                f"Wave {w+2} class budget differs")
        require(Counter(r["purpose"] for r in wave) == dict(zip(PURPOSES, PURPOSE_ADDITIONS[w])),
                f"Wave {w+2} purpose budget differs")
        for i in range(0, 500, 100):
            group = wave[i:i+100]
            openings = Counter(r["dewey_section"] for r in group if r["purpose"] == "breadth")
            require(all(n == 5 and code not in counts for code, n in openings.items()),
                    f"Split or repeated opening in batch {group[0]['batch']}")
            for r in group:
                code = r["dewey_section"]
                require(r["purpose"] == "breadth" or counts[code] >= 5, f"Unopened section {code}")
                counts[code] += 1
        total += len(wave)
        history += distribution(wave, 1)["900"]
        assessed = counts - defaults
        qualified = sum(n >= 5 for n in assessed.values())
        print(f"{total:,} guides, {history:,} in 900 ({history/total:.2%}), "
              f"{len(counts)} sections, {qualified} with five individual assessments")
    require({s[:2] for s in counts} == {f"{i:02}" for i in range(100)} - {"04"},
            "Changed division occupancy")
    require(len(counts) == 631 and {k: n for k, n in counts.items() if n < 5} == {"216": 1},
            "Check section counts and the unresolved 216 record")
    require(sum(defaults.values()) == 2433 and sum(assessed.values()) == 7567 and qualified >= 600
            and total == 10000 and history == 2034, "Unexpected final totals")


    moves = read(WAVE.parent / "road-to-7500/CLASSIFICATION-REVIEW.tsv")
    original = {r["entry_path"]: r["dewey_section"] for r in before}
    require(len(moves) == 6 and all(original[m["entry_path"]] == m["current"] for m in moves),
            "Check the six outstanding classifications")
    for mask in range(1 << len(moves)):
        scenario = counts.copy()
        for bit, move in enumerate(moves):
            if mask & (1 << bit):
                scenario[move["current"]] -= 1
                scenario[move["scenario_only"]] += 1
        require(sum(scenario.values()) == 10000 and sum(n >= 5 for n in scenario.values()) == 630
                and len(+scenario) == 630 + scenario["216"], f"Unexpected scenario {mask}")


def read_guide(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def verify_articles(before, rows, final):
    paths = [r["entry_path"] for r in before + rows]
    require(len(set(p.casefold() for p in paths)) == 10000, "Duplicate guide path")
    with ThreadPoolExecutor(max_workers=8) as pool:
        pages = dict(zip(paths, pool.map(read_guide, paths)))
    legacy, current = set(paths[:8000]), set(paths[8000:])
    labels = {}
    for path, page in pages.items():
        heading = re.search(r"^# (.+)$", page, re.M)
        require(heading and title_key(heading[1]), f"Missing title in {path}")
        labels[path] = heading[1]
    titles = {title_key(labels[p]) for p in legacy}
    new_titles = {title_key(labels[p]) for p in current}
    require(len(new_titles) == 2000 and titles.isdisjoint(new_titles), "Reused title")
    bib = json.loads(read_guide(".mkdocs/references.json"))
    refs = {r["id"]: r for r in bib}
    require(len(bib) == len(refs), "Repeated bibliography identifier")
    questions = {r["entry_path"]: r["reader_question"] for r in rows}
    require(len({title_key(q) for q in questions.values()}) == len(current), "Repeated question")
    used, urls = set(), set()
    calls = 0
    routes = defaultdict(list)
    index_path = "context/waves/road-to-10000/READING-PATHS.md"
    index = read_guide(index_path)
    for r in rows:
        path, home, nxt = r["entry_path"], r["inbound_entry"], r["next_reading"]
        body, sep, links = pages[path].partition("\n## See also\n")
        require(home in legacy and nxt in current and nxt != path and r["topic"] and r["scope"]
                and questions[path].endswith("?"), f"Missing record in {path}")
        require(body.startswith(f"# {labels[path]}\n\n") and sep and "\n## " in body
                and "\n## " not in links, f"Malformed guide {path}")
        def dest(source, target):
            return "](" + posixpath.relpath(target, posixpath.dirname(source)) + ")"
        require(f"\n## {r['topic']}\n" in pages[home]
                and dest(home, path) + " · " + questions[path] in pages[home]
                and dest(path, home) in links and dest(path, nxt) + " · " + questions[nxt] in links,
                f"Broken entry, return or next question for {path}")
        citations = CITATION.findall(body)
        require(len(citations) == pages[path].count("[@") == int(r["inline_citation_calls"])
                and len(set(citations)) >= 2, f"Check citation locators in {path}")
        for sid, locator in citations:
            ref = refs.get(sid, {})
            url = ref.get("URL", "")
            require(locator.strip() and ref.get("title") and urlsplit(url).scheme in {"http", "https"}
                    and urlsplit(url).netloc and not re.search(r"\s", url), f"Bad source {sid} in {path}")
            used.add(sid)
            urls.add(url)
        calls += len(citations)
        if r["purpose"] == "route":
            routes[r["topic"]].append(r)
    require({k for k in refs if k.startswith("r100b")} == {k for k in used if k.startswith("r100b")},
            "Orphaned bibliography entry")
    require(len(routes) == index.count("\n### ") == 96, "Reading path count")
    for topic, group in routes.items():
        require(len(group) == 5 and len({r["batch"] for r in group}) == 1
                and f"\n### {topic}\n" in index, f"Missing or split reading path {topic}")
        part = index.partition(f"\n### {topic}\n")[2].split("\n##", 1)[0]
        five = [r["entry_path"] for r in group]
        require([r["next_reading"] for r in group] == five[1:] + five[:1]
                and len(re.findall(r"^[1-5]\. \[", part, re.M)) == 5
                and all(dest(index_path, p) in part for p in five), f"Check order on {topic}")
    if final:
        sys.path.insert(0, str(ROOT / "tools"))
        from guide_routes import catalog_routes, guide_module
        require({p[:-3] for p in paths} == catalog_routes(), "Inventory differs from the browse catalog")
        require(all(guide_module(p) == p.split("/", 1)[0] for p in paths), "Unrecognized guide route")
    print(f"Checked {len(rows):,} new guides, {calls:,} citation calls, {len(urls):,} source URLs, "
          f"{len(routes)} reading paths and all 100 division budgets.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--final", action="store_true", help="Include browse and search route checks")
    parser.add_argument("--delivered-catalog", type=Path, help="Write a local TSV of all 10,000 assignments")
    args = parser.parse_args()
    before, rows = baseline(), delivery()
    verify_mix(before, rows)
    verify_articles(before, rows, args.final)
    if args.delivered_catalog:
        with args.delivered_catalog.open("xb") as stream:
            stream.write(previous["catalog"](before + rows))


if __name__ == "__main__":
    main()
