"""Generate browse pages for the guides shipped by MkDocs."""
from collections import defaultdict
from pathlib import Path, PurePosixPath
import re
import sys

from mkdocs.structure.files import File

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from guide_routes import guide_module

CARD_HEADING = re.compile(r"^### (0|(?:10|[2-9JQKA])[♣♦♥♠]) — (.+)$")
MODULE_HEADING = re.compile(r"^\*\*`([a-z][a-z0-9-]*)/`\*\*")
SUITS = str.maketrans("♣♦♥♠", "CDHS")


def label(slug):
    return slug.replace("-", " ").capitalize()


def guide_order(source):
    stem = PurePosixPath(source).stem
    number, _, topic = stem.partition("-")
    if number.isdecimal():
        return (0, int(number), topic)
    return (1, 0, stem)


def on_files(files, config):
    modules = defaultdict(list)
    for file in files:
        if not file.inclusion.is_included() or not file.is_documentation_page():
            continue
        module = guide_module(file.src_uri)
        if module is not None:
            modules[module].append(file.src_uri)

    index = ["# Guide directory", "", "Browse guides by module."]
    initial = None
    for module, guides in sorted(modules.items()):
        if module[0] != initial:
            initial = module[0]
            index.extend(["", f"## {initial.upper()}", ""])
        title = label(module)
        index.append(f"- [{title}]({module}.md) ({len(guides)})")
        page = [f"# {title}", "", "[All modules](index.md)", ""]
        for source in sorted(guides, key=guide_order):
            kind, number, topic = guide_order(source)
            title = label(topic) if kind else f"{number:02d} · {label(topic)}"
            page.append(f"- [{title}](../{source})")
        add_page(files, config, f"guides/{module}.md", page)

    add_page(files, config, "guides/index.md", index)
    add_cards(files, config, modules)
    return files


def add_cards(files, config, modules):
    inventory = files.get_file_from_path("BILL-OF-MATERIALS.md")
    cards = {}
    code = None
    for line in inventory.content_string.splitlines():
        if line.startswith(("## ", "### ")):
            heading = CARD_HEADING.match(line)
            code = heading[1].translate(SUITS) if heading else None
            if heading:
                cards[code] = [f"# {heading[1]} — {heading[2]}", ""]
        module = MODULE_HEADING.match(line)
        if code and module and module[1] in modules:
            cards[code].append(f"- [{label(module[1])}](../guides/{module[1]}.md)")

    for code, page in cards.items():
        if len(page) == 2:
            raise ValueError(f"Card {code} has no published modules")
        add_page(files, config, f"cards/{code}.md", page)


def on_page_markdown(markdown, page, config, files):
    module = guide_module(page.file.src_uri)
    if module is None:
        return markdown
    return markdown + f"\n\n[All guides in {label(module)}](../guides/{module}.md)\n"


def add_page(files, config, path, lines):
    if files.get_file_from_path(path) is not None:
        raise ValueError(f"Generated guide directory would replace {path}")
    files.append(File.generated(config, path, content="\n".join(lines) + "\n"))
