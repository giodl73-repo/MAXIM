# MAXIM search

`maxim-search` is a reusable Rust crate and native index builder. The same query
engine runs in a browser worker through `wasm-bindgen`; GitHub Pages serves its
WASM, adapter, and precomputed index. No server or API key is required. The
interface lives at `/MAXIM/explore/`, linked from the MkDocs navigation.
The **Guides** tab lists published numbered guides by module. Each numbered
guide links back to its module's complete list.

## Reproduce

Install Rust 1.95.0 (including `wasm32-unknown-unknown`), Python 3.12.16, Node 22,
and wasm-bindgen-cli 0.2.127 (`cargo install wasm-bindgen-cli --version 0.2.127
--locked`). From this repository's root:

```sh
python -m pip install -r requirements-build.lock
python tools/build_inputs.py
cargo test --locked
cargo clippy --locked --all-targets --all-features -- -D warnings
cargo fmt --check
python tools/build-site.py --site site/MAXIM
```

Serve that output with `python -m http.server 8000 --directory site` and open
`http://localhost:8000/MAXIM/explore/`. To run browser checks against the same
built project prefix (including WASM execution, result links, empty results,
module filtering, mobile layout, and load failure):

```sh
npm ci
npx playwright install chromium
npm test
```

Build into a new `site/` folder; existing outputs and links/junctions are refused.
Outside Git, supply `--expected-source-head <trusted-commit>` to `build-site.py`
and `check-search.py`. They verify the complete restored source instead of
inventing Git state. See [complete source custody](source-downloads.md).

The Pages workflow runs the native tests, builds the complete library and search
assets, and runs browser checks before uploading a deployment artifact. Only
the default branch deploys. Repository Pages settings must select GitHub Actions.

The generator requires the exact Python patch version and distribution pins in
`requirements-build.lock`; `build_inputs.py` checks them before rendering. Rust
native consumers do not need this Python environment. The separately verified
`python-inputs/` capsule (see its source README) preserves the original
locked wheels for Windows/Linux x64 and corresponding source distributions.
CI installs them into a fresh venv without a package index and compares the
complete installed environment before and after the build. Compiler, interpreter
and browser prerequisites remain separate. Full source archive and deployed-byte
verification remain tracked in the self-service wave.
Do not assume a new Python/Markdown environment regenerates an old index exactly.

## Data and query contract

- `tools/build-search.py` reads the built MkDocs `search/search_index.json`.
  Numbered guide URLs and headings are authoritative; metadata, hidden process
  files, and duplicated generated corpora are excluded from the Rust index.
- The native `maxim-index entries.json index.json` binary builds sorted posting
  lists once, at publication time. Browser startup deserializes and validates
  the index; queries do not tokenize the corpus again.
- Native exact search uses case-insensitive Unicode alphanumeric token
  intersection. The interactive search removes common question words when a
  query reads like an English question. It prefers results that match every
  remaining keyword. If none qualify, it can match a subset of the keywords
  or surface a heading with the most specific term. The original question
  stays visible, and readers can clear subject and module filters together.
- Interactive ranking gives less weight to generic reference and navigation
  headings and more weight to matches in the guide's route. Section results
  show their parent guide title when it is available. The displayed page puts
  the first match from each guide before repeat matches from the same guide.
- Ranking combines document-frequency weighting, saturating term frequency,
  body-length normalization, and a title boost. It is lexical relevance, not
  factual confidence or Gold certification.
- Queries are limited to 512 UTF-8 bytes and 16 distinct words. Empty, unknown,
  or oversized queries return no hits. Results are deterministic, ties sort by
  URL, and the result limit is clamped to 100 while total counts remain exact.
- Queries start with the shortest posting list and binary-search the remaining
  lists. Top-k storage is bounded to 101 hits. Module filtering is exact.
- Index schema v1 rejects unsupported versions and invalid posting IDs, order,
  or weights before use. The UI renders text nodes, confines result URLs to the
  site, ignores stale replies, and displays a usable failure state.

Search starts with a compact, publication-built guide-title index. The first
query searches titles immediately and loads the complete index on demand.
The **Search guide titles only** option keeps the search on the compact
index and cancels a full-text download in progress. The query, filters and
title mode can be shared in the URL. Both indexes are compressed with deterministic gzip and verified against digests from the
build manifest before decompression. The worker also verifies the WASM bytes
before initialization.

Dewey filters use the article assignments in the release ledgers. The subject
menu offers the ten classes and their divisions by name. Counts reflect the
current module before applying the selected Dewey filter.

Starting with a module or subject and an empty search box opens an alphabetical
list with 20 titles per page. Browsing counts guides and starts from the
compact title index. Full text loads when the reader enters a query, and its
counts can include multiple sections from the same guide. The URL stores the
filters and the current browse page.

When an unaccented spelling gives weak results, Explore can try an accented
spelling found in the guide titles and show the keywords it used. A zero-hit
query can suggest a one-edit correction. A query with only a few weak results
can suggest a broader topic when a guide title supports it. These suggestions
ask the reader before replacing the query. Explore can also offer a related
library term for common wording, such as `bicameral` for questions about
two houses of parliament. It checks for matches under the current filters
before offering the term.

If the full-text download fails or exceeds its download deadline, the worker
keeps the title index available. Readers can keep searching and browsing titles
or retry full text with the same query and filters.

Stop search terminates the worker. Retry search starts a new worker and retains
the query and filters. Initial loading has a two-minute deadline, and later
full-text searches have a fifteen-second deadline. Requests and worker
generations keep older results from replacing newer searches.

The query interface is the primary entry finder. Material navigation pruning
keeps guide pages from embedding the complete library navigation repeatedly.
The build enforces a total published-site budget below 1 GB for GitHub Pages.

## Reuse and licensing

Use `Index::build(Vec<Entry>)`, `Index::to_json`, `Index::from_json`, and
`Index::search(query, module, limit)` in native Rust. Enable `wasm` to expose
`SearchIndex` to JavaScript. The crate has no TRACKER-relative dependency.

Software is MIT under `LICENSE.md`; guides and generated corpus/index text
remain CC BY-NC 4.0. Source and compiled WASM downloads are available in the UI.
Crate packaging excludes guide content. Do not publish a content-bearing index
under the software license.

## BICK crate role

The maxim-search package owns the maxim-index CLI and the browser WASM entry
point. Its binary role reflects those entry points. BICK reports the
colocated library as an advisory because no other workspace package consumes
it. At base c47dc46f3, BICK enforcement passed after the role declaration.
Seven locked tests, strict all-feature Clippy, formatting, and the locked
wasm32 build check also passed.

## Subject catalog

Generate the optional sidecar with `tools/build-subject-catalog.py` in the
locked MkDocs Python environment. Supply the published gzip index and the
matching source commit. Use `--dewey-path` for an existing catalog TSV in that
commit, and `--reviewed` for reviewed concept, subject, and passage assertions.

~~~sh
python tools/build-subject-catalog.py --revision SOURCE_COMMIT --index index.json.gz --output subject-catalog.json
~~~

The catalog joins one record per published guide with its article metadata and
indexed passages. Guide IDs come from frontmatter or the source registry
in `catalog/guide-source-ids.tsv`. The builder rejects conflicting assignments.
When moving a registered guide, update its path in the registry and retain its
ID. Use `--require-source-ids` to reject missing assignments. Without that
flag, a path-derived ID is marked explicitly. Imported Dewey entries retain
their original assignment basis. The generator records the uncompressed index
hash, source commit, and registry hash.

Title and heading candidates, acronym pairs and passage types are unreviewed
proposals. Reviewed concepts identify a particular guide and anchor, with
a rationale and the modules in which the association applies. The sidecar
does not participate in Explore ranking by default.

See the [search-quality plan](../context/waves/2026-12-30-search-quality/WAVE.md) for the next relevance and passage-linking work.
