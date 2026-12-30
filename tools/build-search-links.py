"""Validate and compile MAXIM's reviewed search links for a pinned catalog."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def compile_links(graph, catalog, index_raw):
    if graph["schema"] != "maxim.search-links.v1" or catalog["schema"] != "maxim.subject-catalog.v1":
        raise ValueError("Unexpected search link or subject catalog schema")
    if sha(index_raw) != catalog["index_sha256"]:
        raise ValueError("Catalog and search index revisions differ")
    entries = {entry["url"]: entry for entry in json.loads(index_raw)["entries"]}
    modules = {entry["section"] for entry in entries.values()}
    concepts = graph["concepts"]
    for id_, concept in concepts.items():
        if not id_ or not concept["label"].strip() or not concept["aliases"]:
            raise ValueError(f"Incomplete concept {id_}")
        if not concept["subjects"] or set(concept["subjects"]) - modules:
            raise ValueError(f"Unknown subject on {id_}")
    for edge in graph["relationships"]:
        if edge["source"] not in concepts or edge["target"] not in concepts or edge["source"] == edge["target"]:
            raise ValueError(f"Invalid concept relationship: {edge}")
        if edge["relation"] not in {"broader_than", "narrower_than", "related_to", "contrasts_with"}:
            raise ValueError(f"Unknown concept relationship: {edge}")
        if edge["evidence"] not in entries:
            raise ValueError(f"Missing relationship evidence: {edge}")
    links = []
    seen = set()
    stale = []
    for link in graph["links"]:
        id_ = link["id"]
        if id_ in seen or not link["concepts"] or set(link["concepts"]) - concepts.keys():
            raise ValueError(f"Duplicate link or unknown concept on {id_}")
        seen.add(id_)
        if link["review_status"] not in {"proposed", "reviewed", "stale"}:
            raise ValueError(f"Unknown review state on {id_}")
        if link["review_status"] != "reviewed":
            continue
        if not link["evidence"].strip() or not link["source_revision"] or not link["anchor"]:
            raise ValueError(f"Incomplete review on {id_}")
        guide = catalog["guides"].get(link["guide_id"])
        url = guide["url"] + "#" + link["anchor"] if guide else ""
        passage = entries.get(url)
        if not passage or sha(passage["text"].encode()) != link["passage_sha256"]:
            stale.append(id_)
            continue
        links.append({
            "id": id_,
            "concepts": link["concepts"],
            "guide_id": link["guide_id"],
            "treatment": link["treatment"],
            "entry": {**passage, "text": passage["text"][:650]},
        })
    return {
        "schema": "maxim.search-link-lookup.v1",
        "index_sha256": catalog["index_sha256"],
        "concepts": concepts,
        "links": links,
        "stale_links": stale,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--index", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = compile_links(
        read_json(args.graph), read_json(args.catalog), gzip.decompress(args.index.read_bytes())
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{len(result['links'])} reviewed links, {len(result['stale_links'])} stale links")


if __name__ == "__main__":
    main()
