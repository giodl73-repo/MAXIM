"""Identify published guides consistently across browse and search."""
import csv
from functools import cache
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


DELIVERY_WAVES = (5500, 6000, 6500, 7000, 7500, 8000, 10000)


@cache
def catalog_divisions():
    waves = Path(__file__).resolve().parents[1] / "context/waves"
    # The audited snapshot includes the revised assignments for the first 5,000 guides.
    catalogs = [waves / "dewey-section-audit/DEWEY-ENTRIES.tsv"]
    for milestone in DELIVERY_WAVES:
        catalogs.extend(sorted((waves / f"road-to-{milestone}").glob("BATCH-*-DELIVERY.tsv")))
    routes = {}
    for catalog in catalogs:
        with catalog.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                code = row["dewey_section"]
                path = row["entry_path"].removesuffix(".md")
                if path in routes:
                    raise ValueError(f"Duplicate Dewey assignment: {path}")
                routes[path] = code[:2] + "0"
    return routes


@cache
def catalog_routes():
    return set(catalog_divisions())


def guide_module(location):
    """Return the module for a numbered or cataloged local guide."""
    url = urlsplit(location)
    path = unquote(url.path)
    parts = path.strip("/").split("/")
    if (
        url.scheme
        or url.netloc
        or path.startswith("/")
        or len(parts) != 2
        or not re.fullmatch(r"[a-z][a-z0-9-]*", parts[0])
    ):
        return None
    if re.match(r"^[0-9]{2,}-", parts[1]) or path.rstrip("/").removesuffix(".md") in catalog_divisions():
        return parts[0]
    return None
