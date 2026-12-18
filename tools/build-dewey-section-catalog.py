"""Build the 5,000-entry Dewey section snapshot from the release ledgers."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WAVES = ROOT / "context/waves"
RELEASE = WAVES / "road-to-5000"
OUTPUT = WAVES / "dewey-section-audit"


def read_tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path, headers, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def read_rules(rules_path):
    modules, articles = {}, {}
    for line in rules_path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        number, *selectors = line.split()
        if not re.fullmatch(r"[0-9]{3}", number):
            raise ValueError(f"Invalid section {number}")
        for selector in selectors:
            module, separator, identifiers = selector.partition("/")
            if not separator:
                if module in modules:
                    raise ValueError(f"Duplicate module rule: {module}")
                modules[module] = number
                continue
            for identifier in identifiers.split(","):
                key = (module, identifier)
                if key in articles:
                    raise ValueError(f"Duplicate article rule: {key}")
                articles[key] = number
    return modules, articles


def main():
    baseline = read_tsv(RELEASE / "DEWEY-ENTRIES.tsv")
    added = [
        row for path in sorted(RELEASE.glob("BATCH-*-DELIVERY.tsv"))
        for row in read_tsv(path)
    ]
    paths = [row["entry_path"] for row in baseline + added]
    if len(paths) != 5000 or len(set(paths)) != 5000:
        raise ValueError("Expected 5,000 unique published article paths")

    for row in added:
        article = ROOT / row["entry_path"]
        heading = re.search(r"^# (.+)$", article.read_text(encoding="utf-8-sig"), re.M)
        if not heading:
            raise ValueError(f"Missing title: {article}")
        row.update(title=heading[1], assignment_basis="delivery-ledger")

    modules, articles = read_rules(OUTPUT / "SECTION-RULES.txt")
    seen_modules, seen_articles = set(), set()
    catalog = []
    pending = []
    before = Counter()
    after = Counter()
    statuses = Counter()
    for row in baseline + added:
        path = row["entry_path"]
        if not (ROOT / path).is_file():
            raise ValueError(f"Missing article: {path}")
        previous = row["dewey_division"]
        section = previous
        original_basis = row["assignment_basis"]
        module, _, name = path.partition("/")
        key = (module, name.partition("-")[0])
        if key in articles:
            seen_articles.add(key)
            section = articles[key]
            status = "article-rule"
        elif original_basis == "module-default" and module in modules:
            seen_modules.add(module)
            section = modules[module]
            status = "section-from-module"
        elif original_basis == "module-default":
            status = "module-review-needed"
        elif previous.endswith("0"):
            status = "broad-assignment-review"
        else:
            status = "prior-section"
        basis = "module-default" if original_basis == "module-default" and status != "article-rule" else "entry-assessed"
        record = (section, section[:2] + "0", section[0] + "00", path, row["title"], basis, previous, original_basis, status)
        catalog.append(record)
        if basis == "module-default" or status == "broad-assignment-review":
            pending.append(record)
        before[previous] += 1
        after[section] += 1
        statuses[section, status] += 1

    if set(modules) - seen_modules or set(articles) - seen_articles:
        raise ValueError(f"Unused selectors: {set(modules) - seen_modules}, {set(articles) - seen_articles}")

    headers = (
        "dewey_section", "dewey_division", "dewey_class", "entry_path", "title", "assignment_basis",
        "previous_code", "previous_basis", "section_status",
    )
    write_tsv(OUTPUT / "DEWEY-ENTRIES.tsv", headers, sorted(catalog))
    write_tsv(OUTPUT / "REVIEW-QUEUE.tsv", headers, sorted(pending, key=lambda row: (row[8], row[3])))
    state_names = (
        "prior-section", "article-rule", "section-from-module",
        "broad-assignment-review", "module-review-needed",
    )
    write_tsv(
        OUTPUT / "SECTION-COUNTS.tsv", ("code", "before", "after", *state_names),
        (
            (code, before[code], after[code], *(statuses[code, state] for state in state_names))
            for code in (f"{index:03d}" for index in range(1000))
            if before[code] or after[code]
        ),
    )
    print(f"{len(catalog)} articles, {sum(row[0] != row[6] for row in catalog)} changed codes, "
          f"{len(before)} to {len(after)} occupied codes, {len(pending)} queued")
    print(Counter(row[8] for row in catalog))


if __name__ == "__main__":
    main()
