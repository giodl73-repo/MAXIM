"""Build evidence-backed guide metadata from the same revision as a published index."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

import yaml


ROOT = Path(__file__).resolve().parents[1]
SOURCE_IDS = ROOT / "catalog" / "guide-source-ids.tsv"
REGISTERED_ID = re.compile(r"maxim:guide:[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}")
NAVIGATION = re.compile(
    r"^(references|sources|bibliography|see also|cross[- ]references|further reading|"
    r"all guides|related (topics|guides)|table of contents)\b",
    re.IGNORECASE,
)
GENERIC_HEADING = re.compile(
    r"^(the big picture|common confusion points|decision cheat sheet|overview|summary)\b",
    re.IGNORECASE,
)
ACRONYM = re.compile(r"\b([A-Za-z][A-Za-z-]*(?:[ -][A-Za-z][A-Za-z-]*){1,7})\s*\(([A-Z][A-Z0-9]{1,7})\)")
WORD = re.compile(r"[^\W_]+", re.UNICODE)
FRONTMATTER_FIELDS = {"id", "title", "source_custody", "concepts", "root_concepts", "index_roles"}
FRONTMATTER_LISTS = {"concepts", "root_concepts", "index_roles"}
YAML_LOADER = getattr(yaml, "CBaseLoader", yaml.BaseLoader)
TREATMENT_TYPES = {
    "comparison": re.compile(r"\b(vs\.?|versus|comparison|difference|trade[- ]offs?)\b", re.I),
    "procedure": re.compile(r"\b(how to|workflow|step[- ]by[- ]step|procedure|setup)\b", re.I),
    "troubleshooting": re.compile(r"\b(troubleshoot\w*|debug\w*|diagnos\w*|failure modes?|pitfalls?)\b", re.I),
    "worked_example": re.compile(r"\b(worked (example|problem)|case study|example)\b", re.I),
    "explanation": re.compile(r"\b(definition|mechanism|principles?|fundamentals|what is)\b", re.I),
}


def git(*args, **kwargs):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], **kwargs)


def revision_tree(revision):
    tree = {}
    for record in git("ls-tree", "-r", "-z", revision).split(b"\0"):
        if record:
            metadata, path = record.split(b"\t", 1)
            _, kind, oid = metadata.split()
            if kind == b"blob":
                tree[path.decode()] = oid
    return tree


def read_blob(process, oid):
    process.stdin.write(oid + b"\n")
    process.stdin.flush()
    observed, kind, size = process.stdout.readline().split()
    if observed != oid or kind != b"blob":
        raise ValueError(f"Unexpected Git object {observed.decode()}")
    raw = process.stdout.read(int(size))
    if len(raw) != int(size) or process.stdout.read(1) != b"\n":
        raise ValueError("Truncated Git blob stream")
    return raw


def frontmatter(raw, path):
    source = raw.decode("utf-8-sig")
    if not source or source.splitlines()[0].rstrip() != "---":
        return {}, "absent"
    sections = re.split(r"^---[ \t]*\r?$", source, maxsplit=2, flags=re.M)
    if len(sections) != 3:
        raise ValueError(f"Unclosed guide frontmatter: {path}")
    basis = "yaml"
    try:
        header = yaml.load(sections[1], Loader=YAML_LOADER)
    except yaml.YAMLError:
        # Older guides wrote flat fields with unquoted colons in titles.
        # Recover the fields we consume and keep that provenance in the catalog.
        basis = "legacy_flat"
        header = {}
        for line in sections[1].splitlines():
            key, separator, value = line.partition(":")
            if not separator or key not in FRONTMATTER_FIELDS:
                continue
            if key in header:
                raise ValueError(f"Duplicate frontmatter field {key}: {path}")
            value = value.strip()
            header[key] = yaml.load(value, Loader=YAML_LOADER) if key in FRONTMATTER_LISTS else value
    if not isinstance(header, dict):
        raise ValueError(f"Invalid guide frontmatter: {path}")
    if "id" in header and (not isinstance(header["id"], str) or not header["id"]):
        raise ValueError(f"Invalid guide ID: {path}")
    return header, basis


def term_list(header, key):
    value = header.get(key, [])
    if not isinstance(value, list) or any(not isinstance(term, str) for term in value):
        raise ValueError(f"Expected a list of strings for {key} on {header.get('id', 'guide without a source ID')}")
    return list(dict.fromkeys(value))


def alias_proposals(text, url):
    for match in ACRONYM.finditer(text[:1500]):
        phrase, acronym = match.groups()
        if any(char.isdigit() for char in acronym):
            continue
        words = WORD.findall(phrase)
        words = words[-len(acronym):]
        if len(words) == len(acronym) and "".join(word[0].upper() for word in words) == acronym:
            yield {"label": " ".join(words), "alias": acronym, "evidence": url}


def read_dewey(revision, source):
    if not source:
        return {}
    raw = git("show", f"{revision}:{source}").decode("utf-8-sig")
    assignments = {}
    for row in csv.DictReader(io.StringIO(raw), delimiter="\t"):
        path = row["entry_path"]
        if path in assignments:
            raise ValueError(f"Duplicate Dewey assignment for {path}")
        if not all(re.fullmatch(r"[0-9]{3}", row[field]) for field in ("dewey_class", "dewey_division")):
            raise ValueError(f"Invalid Dewey assignment for {path}")
        if not row["assignment_basis"].strip():
            raise ValueError(f"Invalid Dewey assignment basis for {path}")
        assignments[path] = {
            "division": row["dewey_division"],
            "class": row["dewey_class"],
            "assignment_basis": row["assignment_basis"],
        }
    return assignments


def read_source_ids(path):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    entries = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")), delimiter="\t")
    if entries.fieldnames != ["source_path", "source_id"]:
        raise ValueError("Expected source_path and source_id columns in guide registry")
    registry = {}
    used_ids = set()
    for row in entries:
        source_path, source_id = row["source_path"], row["source_id"]
        if (not source_path or not source_path.endswith(".md") or "\\" in source_path or
                len(source_path.split("/")) != 2 or any(part in {"", ".", ".."} for part in source_path.split("/"))):
            raise ValueError(f"Invalid registered guide path {source_path!r}")
        if not source_id or not REGISTERED_ID.fullmatch(source_id):
            raise ValueError(f"Invalid registered source ID for {source_path}")
        if source_path in registry or source_id in used_ids:
            raise ValueError(f"Duplicate registered path or source ID for {source_path}")
        registry[source_path] = source_id
        used_ids.add(source_id)
    return registry, {"sha256": hashlib.sha256(raw).hexdigest(), "assignments": len(registry)}


def resolve_guide_id(header, source_path, registry):
    inline = header.get("id")
    registered = registry.get(source_path)
    if inline and registered and inline != registered:
        raise ValueError(f"Conflicting frontmatter and registered source IDs for {source_path}")
    if inline:
        return inline, "source"
    if registered:
        return registered, "registry"
    return f"maxim:catalog:{source_path.removesuffix('.md')}", "catalog_path"


def guide_metadata(header, metadata_basis, id_basis, path, guide, entries, dewey):
    root = next((entry for entry in entries if entry["url"] == guide), None)
    if root is None:
        raise ValueError(f"Missing root entry for {guide}")
    if any(entry["section"] != root["section"] for entry in entries):
        raise ValueError(f"Conflicting modules for {guide}")
    title = header.get("title") or root["title"]
    if not isinstance(title, str):
        raise ValueError(f"Invalid title for {path}")
    proposals = {}
    passages = []
    for entry in entries:
        url = entry["url"]
        heading = entry["title"].strip()
        if NAVIGATION.search(heading):
            continue
        if url != guide and len(entry["text"]) >= 120:
            types = [name for name, pattern in TREATMENT_TYPES.items() if pattern.search(heading)]
            passages.append({
                "url": url,
                "heading": heading,
                "proposed_types": types,
                "proposed_topic": None if GENERIC_HEADING.search(heading) else heading,
            })
        for alias in alias_proposals(entry["text"], url):
            key = (alias["label"].casefold(), alias["alias"])
            if len(proposals) < 12:
                proposals.setdefault(key, alias)
    return {
        "path": path,
        "id_basis": id_basis,
        "metadata_basis": metadata_basis,
        "url": guide,
        "title": title,
        "module": root["section"],
        "catalog_status": header.get("source_custody"),
        "concepts": term_list(header, "concepts"),
        "root_concepts": term_list(header, "root_concepts"),
        "index_roles": term_list(header, "index_roles"),
        "dewey": dewey.get(path),
        "proposal_review_state": "unreviewed",
        "proposed_focus": {"label": title, "evidence": guide},
        "proposed_aliases": list(proposals.values()),
        "passages": passages,
    }


def reviewed_concepts(source, guides):
    if source is None:
        return {}
    records = json.loads(source.read_text(encoding="utf-8-sig"))
    guide_by_url = {guide["url"]: (guide_id, guide) for guide_id, guide in guides.items()}
    modules = {guide["module"] for guide in guides.values()}
    reviewed = {}
    for record in records:
        concept_id = record["id"]
        if concept_id in reviewed:
            raise ValueError(f"Duplicate reviewed concept {concept_id}")
        url = record["url"]
        root = url.split("#", 1)[0]
        guide_id, guide = guide_by_url[root]
        subjects = record["subjects"]
        if not subjects or set(subjects) - modules or set(record.get("requires_subject", [])) - set(subjects):
            raise ValueError(f"Unknown reviewed subject on {concept_id}")
        if not record["evidence"].strip() or not record["label"].strip():
            raise ValueError(f"Missing review evidence or label on {concept_id}")
        if not record["phrases"] or any(
            not group or any(not isinstance(phrase, str) or not WORD.search(phrase) for phrase in group)
            for group in record["phrases"]
        ):
            raise ValueError(f"Missing search phrases on {concept_id}")
        if url != root and not any(passage["url"] == url for passage in guide["passages"]):
            raise ValueError(f"Missing substantive reviewed passage {url}")
        reviewed[concept_id] = {**record, "guide_id": guide_id}
    return reviewed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, help="Exact guide source commit")
    parser.add_argument("--index", required=True, type=Path, help="Published index.json.gz")
    parser.add_argument("--dewey-path", help="Optional catalog TSV path in that commit")
    parser.add_argument("--reviewed", type=Path, help="Optional reviewed concept and passage assertions")
    parser.add_argument("--source-ids", type=Path, default=SOURCE_IDS, help="Guide source ID registry TSV")
    parser.add_argument("--require-source-ids", action="store_true", help="Fail if a guide lacks a source ID")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    revision = git("rev-parse", "--verify", f"{args.revision}^{{commit}}", text=True).strip()
    raw = gzip.decompress(args.index.read_bytes())
    index = json.loads(raw)
    if index["version"] != 1:
        raise ValueError("Expected Maxim index schema v1")
    groups = defaultdict(list)
    seen_urls = set()
    for entry in index["entries"]:
        url = entry["url"]
        if url in seen_urls:
            raise ValueError(f"Duplicate index entry {url}")
        seen_urls.add(url)
        groups[url.split("#", 1)[0]].append(entry)
    tree = revision_tree(revision)
    dewey = read_dewey(revision, args.dewey_path)
    registry, registry_summary = read_source_ids(args.source_ids)

    guides = {}
    with subprocess.Popen(
        ["git", "-C", str(ROOT), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE
    ) as process:
        for url, entries in sorted(groups.items()):
            path = unquote(url).rstrip("/") + ".md"
            if path not in tree:
                raise ValueError(f"No source guide at {revision}: {path}")
            header, metadata_basis = frontmatter(read_blob(process, tree[path]), path)
            guide_id, id_basis = resolve_guide_id(header, path, registry)
            if args.require_source_ids and id_basis == "catalog_path":
                raise ValueError(f"Missing source ID for {path}")
            if guide_id in guides:
                raise ValueError(f"Duplicate guide identity {guide_id}")
            guides[guide_id] = guide_metadata(header, metadata_basis, id_basis, path, url, entries, dewey)
        process.stdin.close()
        if process.wait():
            raise ValueError("Git object stream failed")

    reviewed = reviewed_concepts(args.reviewed, guides)
    summary = {
        "guides": len(guides),
        "reviewed_concepts": len(reviewed),
        "modules": len({guide["module"] for guide in guides.values()}),
        "indexed_entries": len(seen_urls),
        "guide_id_bases": Counter(guide["id_basis"] for guide in guides.values()),
        "metadata_bases": Counter(guide["metadata_basis"] for guide in guides.values()),
        "guides_with_concepts": sum(bool(guide["concepts"]) for guide in guides.values()),
        "guides_with_root_concepts": sum(bool(guide["root_concepts"]) for guide in guides.values()),
        "guides_with_dewey": sum(guide["dewey"] is not None for guide in guides.values()),
        "dewey_assignment_bases": Counter(
            guide["dewey"]["assignment_basis"] for guide in guides.values() if guide["dewey"]
        ),
        "guides_with_alias_proposals": sum(bool(guide["proposed_aliases"]) for guide in guides.values()),
        "proposed_aliases": sum(len(guide["proposed_aliases"]) for guide in guides.values()),
        "substantive_passage_candidates": sum(len(guide["passages"]) for guide in guides.values()),
        "passage_type_proposals": Counter(
            kind for guide in guides.values() for passage in guide["passages"] for kind in passage["proposed_types"]
        ),
    }
    catalog = {
        "schema": "maxim.subject-catalog.v1",
        "source_revision": revision,
        "index_sha256": hashlib.sha256(raw).hexdigest(),
        "dewey_source": args.dewey_path,
        "source_id_registry": registry_summary,
        "reviewed_concepts": reviewed,
        "summary": summary,
        "guides": dict(sorted(guides.items())),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
