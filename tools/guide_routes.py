"""Identify numbered guides consistently across browse and search."""
import re
from urllib.parse import unquote, urlsplit


def guide_module(location):
    """Return the module for a local numbered guide path or URL."""
    url = urlsplit(location)
    path = unquote(url.path)
    parts = path.strip("/").split("/")
    if (
        url.scheme
        or url.netloc
        or path.startswith("/")
        or len(parts) != 2
        or not re.fullmatch(r"[a-z][a-z0-9-]*", parts[0])
        or not re.match(r"^[0-9]{2,}-", parts[1])
    ):
        return None
    return parts[0]
