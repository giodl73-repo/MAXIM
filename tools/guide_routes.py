"""Identify published guides consistently across browse and search."""
import csv
from functools import cache
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


@cache
def catalog_routes():
    waves = Path(__file__).resolve().parents[1] / "context/waves"
    # The first 200 additions on the road to 5,000 are in this snapshot.
    # Only batches 2–5 of that wave have separate delivery ledgers.
    catalogs = [waves / "road-to-5000/DEWEY-ENTRIES.tsv"]
    catalogs.extend(sorted((waves / "road-to-5000").glob("BATCH-*-DELIVERY.tsv")))
    catalogs.extend(sorted((waves / "road-to-5500").glob("BATCH-*-DELIVERY.tsv")))
    catalogs.extend(sorted((waves / "road-to-6000").glob("BATCH-*-DELIVERY.tsv")))
    catalogs.extend(sorted((waves / "road-to-6500").glob("BATCH-*-DELIVERY.tsv")))
    catalogs.extend(sorted((waves / "road-to-7000").glob("BATCH-*-DELIVERY.tsv")))
    catalogs.extend(sorted((waves / "road-to-7500").glob("BATCH-*-DELIVERY.tsv")))
    routes = set()
    for catalog in catalogs:
        with catalog.open(encoding="utf-8-sig", newline="") as handle:
            routes.update(
                row["entry_path"].removesuffix(".md")
                for row in csv.DictReader(handle, delimiter="\t")
            )
    return routes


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
    if re.match(r"^[0-9]{2,}-", parts[1]) or path.rstrip("/").removesuffix(".md") in catalog_routes():
        return parts[0]
    return None
