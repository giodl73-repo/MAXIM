"""Check delivered Road to 5,500 articles against the source ledgers."""
import argparse
import csv
import json
import re
from pathlib import Path

from guide_routes import guide_module


ROOT = Path(__file__).resolve().parents[1]
WAVE = ROOT / "context/waves/road-to-5500"
CITATION = re.compile(r"@([\w-]+)")
MARKDOWN_LINK = re.compile(r"\]\(([^)]+\.md)\)")


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=int, default=1, choices=range(1, 6))
    args = parser.parse_args()
    prefix = f"BATCH-{args.batch:02}"
    candidates = read_tsv(WAVE / f"{prefix}-CANDIDATES.tsv")
    deliveries = read_tsv(WAVE / f"{prefix}-DELIVERY.tsv")
    candidate_by_slot = {row["slot"]: row for row in candidates}
    if len(candidates) != 100 or len(candidate_by_slot) != 100:
        raise ValueError("Expected 100 unique candidate slots")
    if not deliveries or len(set(row["slot"] for row in deliveries)) != len(deliveries):
        raise ValueError("Expected a nonempty delivery ledger with unique slots")
    if len(set(row["entry_path"] for row in deliveries)) != len(deliveries):
        raise ValueError("Delivery ledger contains duplicate article paths")

    references = json.loads((ROOT / ".mkdocs/references.json").read_bytes())
    reference_ids = {reference["id"] for reference in references}
    if len(reference_ids) != len(references):
        raise ValueError("Bibliography contains duplicate IDs")

    total_calls = 0
    for row in deliveries:
        candidate = candidate_by_slot[row["slot"]]
        route = row["entry_path"]
        path = ROOT / route
        if row["dewey_section"] != candidate["provisional_dewey_section"]:
            raise ValueError(f"Update the candidate assignment to match {route}")
        if guide_module(route) is None:
            raise ValueError(f"Article route is not recognized: {route}")
        article = path.read_text(encoding="utf-8-sig")
        calls = CITATION.findall(article)
        if not calls or len(calls) != int(row["inline_citation_calls"]):
            raise ValueError(f"Citation count mismatch: {route}")
        if missing := set(calls) - reference_ids:
            raise ValueError(f"Unknown references in {route}: {sorted(missing)}")
        inbound_path = ROOT / row["inbound_entry"]
        inbound = inbound_path.read_text(encoding="utf-8-sig")
        inbound_links = {(inbound_path.parent / link).resolve() for link in MARKDOWN_LINK.findall(inbound)}
        if path.resolve() not in inbound_links:
            raise ValueError(f"Missing planned inbound link: {route}")
        for link in MARKDOWN_LINK.findall(article):
            if not (path.parent / link).is_file():
                raise ValueError(f"Broken local link in {route}: {link}")
        total_calls += len(calls)

    print(f"{prefix}: {len(deliveries)} articles and {total_calls} citation calls passed source checks")


if __name__ == "__main__":
    main()
