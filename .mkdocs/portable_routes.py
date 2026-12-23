"""Flat routes for two auxiliary documents with case-colliding directory URLs."""
import os
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from source_custody import validate_paths

FLAT_DOCUMENTS = {'PUZZLE-HUNT.md', 'context/waves/2026-11-05-search-self-service/VALIDATION.md'}


def on_files(files, config):
    for file in files:
        if file.src_uri in FLAT_DOCUMENTS:
            file.use_directory_urls = False
            file.dest_uri = str(PurePosixPath(file.src_uri).with_suffix('.html'))
            file.url = quote(file.dest_uri, safe='/')
            file.abs_dest_path = os.path.join(file.dest_dir, *PurePosixPath(file.dest_uri).parts)
    validate_paths([file.dest_uri for file in files if file.inclusion.is_included()])
    return files

def on_env(env, config, files):
    # Material's repeated navigation emits template indentation on every page.
    # Trim template whitespace without modifying rendered Markdown or code blocks.
    env.trim_blocks = True
    env.lstrip_blocks = True
    return env


# Only compact Material's list markup. If the theme adds a different element
# (including preformatted text, a script or an SVG), leave that page alone.
_OTHER_MARKUP = re.compile(r"<(?!/?(?:a|div|input|label|li|nav|span|ul)[\s>])")
_LIST_INDENT = re.compile(r"^ +(?=</?(?:li|a|span)[\s>])", re.MULTILINE)


def on_post_page(output, page, config):
    """Keep line breaks and text, trimming repeated indentation before list tags."""
    sidebar = output.find('<nav class="md-nav md-nav--primary')
    start = output.find('<ul class="md-nav__list" data-md-scrollfix>', sidebar)
    end = output.find('<div class="md-content" data-md-component="content">', start)
    if not 0 <= sidebar < start < end < output.find('<article '):
        return output

    navigation = output[start:end]
    if _OTHER_MARKUP.search(navigation):
        return output
    return output[:start] + _LIST_INDENT.sub("", navigation) + output[end:]
