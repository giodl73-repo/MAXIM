"""Verify the Road to 7,000 baseline and candidate allocation."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import unquote, urlsplit


WAVE = Path(__file__).resolve().parent
WAVES = WAVE.parent
ROOT = WAVES.parents[1]


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def title_key(title):
    plain = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", plain.lower()))


def verify_site(site, entries_path, deliveries):
    entries = json.loads(entries_path.read_text(encoding="utf-8"))
    routes = {unquote(urlsplit(entry["url"]).path).rstrip("/") for entry in entries}
    citation_count = 0
    for row in deliveries:
        path = Path(row["entry_path"])
        route = path.with_suffix("").as_posix()
        inbound = Path(row["inbound_entry"]).with_suffix("")
        html = (site / route / "index.html").read_text(encoding="utf-8")
        source = (site / inbound / "index.html").read_text(encoding="utf-8")
        browse = (site / "guides" / path.parent.name / "index.html").read_text(encoding="utf-8")
        references = set(re.findall(r'id="(cite-ref-[^"]+)"', html))
        links = re.findall(r'href="#(cite-ref-[^"]+)"', html)
        require(len(links) == int(row["inline_citation_calls"]) and set(links) <= references,
                f"Unresolved or uncounted citation in {route}")
        require(route in routes and f"{path.stem}/" in source and f"{path.stem}/" in browse,
                f"Missing search, inbound, or browse route for {route}")
        citation_count += len(links)
    print(f"Verified {len(deliveries)} rendered guides, inbound and browse links, "
          f"search export, and {citation_count} citation calls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, help="Write a DEWEY CLI catalog")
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

    candidate_sections = {
        (int(row["batch"]), row["slot"]): row["dewey_section"] for row in candidates
    }
    delivered_paths = set()
    delivered_sections = Counter()
    deliveries = []
    for ledger in sorted(WAVE.glob("BATCH-*-DELIVERY.tsv")):
        batch = int(ledger.name.split("-")[1])
        commissioned = read_tsv(WAVE / f"BATCH-{batch:02d}-COMMISSIONING.tsv")
        commissioned_slots = {row["slot"] for row in commissioned}
        delivered_slots = set()
        batch_deliveries = read_tsv(ledger)
        for row in batch_deliveries:
            slot, path, code = row["slot"], row["entry_path"], row["dewey_section"]
            require(slot not in delivered_slots and slot in commissioned_slots,
                    f"Missing or repeated delivery slot {batch}.{slot}")
            require(candidate_sections.get((batch, slot)) == code,
                    f"Delivered section differs from candidate for {batch}.{slot}")
            require(path not in paths and path not in delivered_paths,
                    f"Delivered path already counted: {path}")
            require((ROOT / path).is_file() and (ROOT / row["inbound_entry"]).is_file(),
                    f"Missing delivery file or entry point for {path}")
            delivered_slots.add(slot)
            delivered_paths.add(path)
            delivered_sections[code] += 1
        deliveries.extend(batch_deliveries)
        require(delivered_slots == commissioned_slots,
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

    if args.catalog:
        with args.catalog.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(["dewey_section", "dewey_division", "dewey_class",
                             "entry_path", "assignment_basis"])
            for row in baseline:
                code = row["dewey_section"]
                writer.writerow([code, code[:2] + "0", code[0] + "00",
                                 row["entry_path"], row.get("assignment_basis", "entry-assessed")])
    print("Verified 6,500 baseline paths, 500 candidates, five batches, and ten class totals.")
    print(f"Occupied sections: {len(before)} at baseline, {projected} projected.")
    print(f"Local delivery: {len(delivered_paths)} new routes, "
          f"{len(paths) + len(delivered_paths)} total, "
          f"{len(set(before) | set(delivered_sections))} occupied sections.")
    if args.site:
        verify_site(args.site, args.search_entries, deliveries)


if __name__ == "__main__":
    main()
