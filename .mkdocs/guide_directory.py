"""Generate area, subject, and module browse pages from the guide inventory."""
from collections import defaultdict
import csv
import json
from pathlib import Path, PurePosixPath
import re
import sys

from mkdocs.structure.files import File

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from guide_routes import DELIVERY_WAVES, guide_module

CARD_HEADING = re.compile(r"^### (0|(?:10|[2-9JQKA])[♣♦♥♠]) — (.+)$")
MODULE_HEADING = re.compile(r"^\*\*`([a-z][a-z0-9-]*)/`\*\*")
SUITS = str.maketrans("♣♦♥♠", "CDHS")
NAVIGATION = Path(__file__).with_name("subject-navigation.json")


def label(slug):
    return slug.replace("-", " ").capitalize()


def area_slug(name):
    return name.lower().replace(" & ", "-").replace(" ", "-")


def guide_order(source):
    stem = PurePosixPath(source).stem
    number, _, topic = stem.partition("-")
    if number.isdecimal():
        return (0, int(number), topic)
    return (1, 0, stem)


def deck(inventory):
    cards = {}
    code = None
    for line in inventory.splitlines():
        if line.startswith(("## ", "### ")):
            heading = CARD_HEADING.match(line)
            code = heading[1].translate(SUITS) if heading else None
            if heading:
                cards[code] = (f"{heading[1]} — {heading[2]}", [])
        module = MODULE_HEADING.match(line)
        if code and module:
            cards[code][1].append(module[1])
    return cards


def on_config(config):
    navigation = json.loads(NAVIGATION.read_text(encoding="utf-8"))
    titles = {code: name for area in navigation["areas"] for code, name in area["subjects"].items()}
    card_nav = next(item["Cards"] for item in config.nav if "Cards" in item)
    for index, entry in enumerate(card_nav):
        identity, path = next(iter(entry.items()))
        code = PurePosixPath(path).stem
        if code in titles:
            card_nav[index] = {f"{titles[code]} · {identity.split()[0]}": path}
    return config


def on_files(files, config):
    modules = defaultdict(list)
    for file in files:
        if file.inclusion.is_included() and file.is_documentation_page():
            module = guide_module(file.src_uri)
            if module is not None:
                modules[module].append(file.src_uri)

    navigation = json.loads(NAVIGATION.read_text(encoding="utf-8"))
    cards = deck(files.get_file_from_path("BILL-OF-MATERIALS.md").content_string)
    delivered_topics = {}
    delivered_titles = {}
    extra_topics = defaultdict(dict)
    for file in files:
        match = re.fullmatch(r"context/waves/road-to-(\d+)/BATCH-\d{2}-DELIVERY.tsv", file.src_uri)
        milestone = int(match[1]) if match else 0
        if milestone >= 6000 and milestone in DELIVERY_WAVES:
            for row in csv.DictReader(file.content_string.splitlines(), delimiter="\t"):
                if row["topic"]:
                    delivered_topics[row["entry_path"]] = row["topic"]
                    if milestone >= 7500:
                        module = PurePosixPath(row["entry_path"]).parent.name
                        extra_topics[module][row["topic"]] = None
                # Slugs lose accents, punctuation and capitalization. The new
                # guides have a plain H1 as their first line.
                if milestone >= 7000:
                    guide = files.get_file_from_path(row["entry_path"])
                    if guide is not None:
                        heading = guide.content_string.partition("\n")[0].strip()
                        if heading.startswith("# "):
                            delivered_titles[row["entry_path"]] = heading[2:]
    for code, additions in navigation["additional_modules"].items():
        cards[code][1].extend(additions)
    titles = {code: name for area in navigation["areas"] for code, name in area["subjects"].items()}
    if len(navigation["areas"]) != 13 or len(titles) != 52 or set(titles) != set(cards) - {"0"}:
        raise ValueError("Every Card needs one subject in the 13 areas")
    titles["0"] = "Read This First"

    owners = {}
    for code, (_, assigned) in cards.items():
        for module in assigned:
            if module not in modules:
                continue
            if module in owners:
                raise ValueError(f"Module {module} has multiple primary subjects")
            owners[module] = code
    if missing := modules.keys() - owners.keys():
        raise ValueError(f"Modules without a subject: {sorted(missing)}")
    if empty := cards.keys() - set(owners.values()):
        raise ValueError(f"Subjects without published modules: {sorted(empty)}")

    index = ["# Guide directory", "", "- [Read This First](../cards/0.md)",
             "- [All modules A–Z](modules.md)", "- [Coverage by area and subject](coverage.md)",
             "", "## Areas", ""]
    coverage = ["# Coverage by area and subject", "",
                "Article counts show where coverage is concentrated. Use the module pages to inspect the topics and the articles waiting for a topic assignment."]
    area_paths = {}
    topic_coverage = ["", "## Topic coverage"]
    for area in navigation["areas"]:
        name = area["name"]
        slug = area_slug(name)
        page = [f"# {name}", "", "[All areas](../index.md)", "", "## Subjects", ""]
        summary = []
        for code, title in area["subjects"].items():
            area_paths[code] = slug
            owned = [module for module in cards[code][1] if owners.get(module) == code]
            count = sum(len(modules[module]) for module in owned)
            page.append(f"- [{title}](../../cards/{code}.md) · {count} articles")
            summary.append((code, title, len(owned), count))
        total = sum(count for _, _, _, count in summary)
        index.append(f"- [{name}](areas/{slug}.md) · {total} articles")
        coverage.extend(["", f"## {name}", "", "| Subject | Modules | Articles |", "| --- | ---: | ---: |"])
        coverage.extend(
            f"| [{title}](../cards/{code}.md) | {size} | {count} |"
            for code, title, size, count in summary
        )
        add_page(files, config, f"guides/areas/{slug}.md", page)

    for code, (identity, assigned) in cards.items():
        page = [f"# {titles[code]}", "", identity, ""]
        if code in area_paths:
            page += [f"[Browse this area](../guides/areas/{area_paths[code]}.md)", ""]
        page += ["## Modules", ""]
        page.extend(
            f"- [{label(module)}](../guides/{module}.md) · {len(modules[module])} articles"
            for module in assigned if owners.get(module) == code
        )
        add_page(files, config, f"cards/{code}.md", page)

    listing = ["# All modules A–Z", "", "[Browse areas](index.md)"]
    initial = None
    for module, guides in sorted(modules.items()):
        if module[0] != initial:
            initial = module[0]
            listing.extend(["", f"## {initial.upper()}", ""])
        title = label(module)
        listing.append(f"- [{title}]({module}.md) ({len(guides)})")
        code = owners[module]
        page = [f"# {title}", "", f"[{titles[code]}](../cards/{code}.md) · [All modules](modules.md)", ""]
        rules = navigation["topics"].get(module, {})
        # Explicit editorial groups need no filename pattern. Keep every
        # previous rule and its ordering for the established guides.
        extra = extra_topics[module]
        groups = module_topics(guides, rules, delivered_topics, delivered_titles, extra)
        for topic, links in groups.items():
            if not links:
                continue
            if rules or extra:
                page.extend([f"## {topic}", ""])
            page.extend(links)
            page.append("")
        add_page(files, config, f"guides/{module}.md", page)
        if rules or extra:
            topic_coverage.extend(["", f"### {title}", "", f"[Browse {title}]({module}.md)", ""])
            topic_coverage.extend(f"- {topic} · {len(links)} articles" for topic, links in groups.items())

    add_page(files, config, "guides/index.md", index)
    add_page(files, config, "guides/modules.md", listing)
    add_page(files, config, "guides/coverage.md", coverage + topic_coverage)
    return files


def module_topics(guides, rules, delivered_topics, delivered_titles, extra=()):
    patterns = [(topic, re.compile(pattern, re.IGNORECASE)) for topic, pattern in rules.items()]
    groups = {topic: [] for topic in rules}
    for topic in extra:
        groups.setdefault(topic, [])
    groups["Other articles"] = []
    for source in sorted(guides, key=guide_order):
        kind, number, slug = guide_order(source)
        topic = delivered_topics.get(source)
        if topic is None:
            topic = next((name for name, pattern in patterns if pattern.search(slug)), "Other articles")
        if topic not in groups:
            raise ValueError(f"Unknown topic {topic!r} for {source}")
        title = delivered_titles.get(source)
        if not title:
            title = label(slug) if kind else f"{number:02d} · {label(slug)}"
        groups[topic].append(f"- [{title}](../{source})")
    return groups


def on_page_markdown(markdown, page, config, files):
    module = guide_module(page.file.src_uri)
    if module is None:
        return markdown
    return markdown + f"\n\n[All guides in {label(module)}](../guides/{module}.md)\n"


def add_page(files, config, path, lines):
    if files.get_file_from_path(path) is not None:
        raise ValueError(f"Generated guide directory would replace {path}")
    files.append(File.generated(config, path, content="\n".join(lines) + "\n"))
