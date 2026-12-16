"""Configure MDKIT citations for MAXIM's MkDocs build."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdkit_citations import CitationExtension


def on_config(config):
    bibliography = Path(config.config_file_path).resolve().parent / "references.json"
    config.markdown_extensions.append(CitationExtension(bibliography=bibliography))
    return config
