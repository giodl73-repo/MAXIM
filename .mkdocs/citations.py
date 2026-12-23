"""Configure MDKIT citations for MAXIM's MkDocs build."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdkit_citations import CitationExtension


def on_config(config):
    bibliography = Path(config.config_file_path).resolve().parent / "references.json"
    # MkDocs creates a Markdown processor for every page. Share only the
    # validated source records for this build, never the page's citation state.
    config.markdown_extensions.append(CitationExtension(bibliography=bibliography, preload=True))
    return config
