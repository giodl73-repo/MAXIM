# MAXIM — A Reference Library

<a href="READING-MAPS.md"><img src="design/maxim-mark.svg" alt="MAXIM radial mark for the reference library" width="104"></a>

MAXIM is a reference library for the moment when you want to understand a
subject well enough to ask a better question. Its **10,000 Markdown guides**
range from introductions to entire fields to close readings of a map, a
museum object or a page from a public record.

## Take a reading path

Start with [Volume 0](read-this-first/00-OVERVIEW.md) for water, fire, shelter,
food, healing, and how to copy the books by hand. If you would rather follow
a topic across fields, try [The Naturalist](READING-MAPS.md#path-1--the-naturalist).
It begins with how we name elements and species, then moves through food,
fermentation, ecology, soils, and freshwater life. For a single topic, use
the [guide search](https://giodl73-repo.github.io/MAXIM/explore/) or browse
the [subject index](index.md). The [96 five-stop reading paths](context/waves/road-to-10000/READING-PATHS.md)
lead through individual guides around a single question.

The library is arranged as 13 sections and 52 volumes, like a deck of cards.
Its subjects run from mathematics and computing to history, art, and the
natural world. The [foreword](FOREWORD.md) explains the organization.
The [Dewey report](context/waves/road-to-10000/COVERAGE-AT-10000.md)
shows how the collection has grown.

**Review roles:** This repo uses
[ROLES](https://github.com/giodl73-repo/CHARTER/tree/main/projects/roles), the `.roles` convention for
repository-local review panels.

---

## Start Here

**[Explore MAXIM](https://giodl73-repo.github.io/MAXIM/explore/)** searches
published guide entries with a reusable Rust inverted index running locally as
WebAssembly. Filter by module and follow results directly to their guide
headings. See [search architecture and build instructions](docs/search.md).

| If you're... | Go to |
|---|---|
| New to the library | [`FOREWORD.md`](FOREWORD.md) — why it exists, how to use it |
| Looking for a specific topic | [`index.md`](index.md) — linked entry points for every section |
| Wondering what's covered | [Dewey division counts](context/waves/road-to-10000/DIVISIONS.tsv) across all five waves |
| Looking for a reading path | [`READING-MAPS.md`](READING-MAPS.md) — 13 curated routes through the library |
| Curious about cross-connections | [`CONCEPT-INDEX.md`](CONCEPT-INDEX.md) — ideas that recur across sections |
| Building physical volumes | [`BILL-OF-MATERIALS.md`](BILL-OF-MATERIALS.md) · [`VOLUMES.md`](VOLUMES.md) · [`COLOPHON.md`](COLOPHON.md) |

---

## The 13 Sections

Each section has its own landing page with a landscape diagram, directory map, and curated entry points. The 10,000 guides span 246 subject directories. [`TRACKER.md`](TRACKER.md) records the earlier directory reviews.

| # | Section | Landing Page |
|---|---|---|
| 1 | Computing & Software | [`sections/computing-software.md`](sections/computing-software.md) |
| 2 | Mathematics & Physics | [`sections/mathematics-physics.md`](sections/mathematics-physics.md) |
| 3 | Mechanics *(classical engineering, antiquity → ~1900)* | [`sections/mechanics.md`](sections/mechanics.md) |
| 4 | Technology *(modern engineering, 1900 →)* | [`sections/technology.md`](sections/technology.md) |
| 5 | Life Sciences | [`sections/life-sciences.md`](sections/life-sciences.md) |
| 6 | Earth & Space | [`sections/earth-space.md`](sections/earth-space.md) |
| 7 | History & Ideas | [`sections/history-ideas.md`](sections/history-ideas.md) |
| 8 | Social Sciences | [`sections/social-sciences.md`](sections/social-sciences.md) |
| 9 | Language & Communication | [`sections/language-communication.md`](sections/language-communication.md) |
| 10 | Arts & Culture | [`sections/arts-culture.md`](sections/arts-culture.md) |
| 11 | Material Culture | [`sections/material-culture.md`](sections/material-culture.md) |
| 12 | Natural World | [`sections/natural-world.md`](sections/natural-world.md) |
| 13 | People *(the Ace — origin and culmination)* | [`sections/people.md`](sections/people.md) |

All 13 sections are **authored end-to-end** (batches 1–13). Style/`@editor` graduation
is largely clean; **factual certification is narrower** — see
[`context/gold/REGISTRY.md`](context/gold/REGISTRY.md) (2 Certified Gold guides;
large Candidate-Hardened backlog) and the honest-gap audits under `context/audits/`.

---

## Companions & Projects

Standalone works that extend the core library.

| Project | What it is |
|---|---|
| [`atlas/`](atlas/00-OVERVIEW.md) | **Atlas** — SVG hybrid maps with Natural Earth coastlines. 52 maps planned, one per volume. |
| [`naturalis/`](naturalis/00-OVERVIEW.md) | **Naturalis** — visual companion to the Natural World section (silhouettes, plates, specimens). |
| [`puzzle-hunt/`](puzzle-hunt/) | **Puzzle Hunt** — layered cryptographic puzzle embedded across the library. |
| [`joker/`](joker/) | **Joker** — the 53rd card. Hidden companion to the deck. |
| [`cards/`](cards/) | **Cards** — one-page summaries, one per volume. |
| [`read-this-first/`](read-this-first/) | **Volume 0** — water, fire, shelter, food, healing, and how to copy these books by hand. |

Full list of library-level initiatives: [`PROJECTS.md`](PROJECTS.md). Expansion process: [`EXPANSION.md`](EXPANSION.md).

---

## Style Contract

Use [the citation guide](docs/citations.md) to link claims to sources and add footnotes.

Every file follows the format established in [`computing/01-PACKAGE.md`](computing/01-PACKAGE.md):

1. **Landscape diagram first** — one picture of the whole territory.
2. **Layer downward** — each section drills into one piece.
3. **ASCII boxes** for system diagrams, flow charts, decision trees.
4. **Tables** for comparisons and cheat sheets.
5. **Old-world → new-world bridges** where prior art exists (universal CS concepts first, widely-known tools second, stack-specific last).
6. **Decision Cheat Sheet** at the end — the "what do I use when" table.
7. **Common Confusion Points** — gotchas called out explicitly.

No guide assumes you're a beginner. No guide assumes you already know the topic. Details in [`CLAUDE.md`](CLAUDE.md).

### BANISH gamepack reference gate

BANISH game seeds may use MAXIM as reference grounding when they name the
concepts, mechanisms, materials, or confusion points that need library support.
A seed is not MAXIM-ready if it only borrows theme language. It becomes
MAXIM-ready when it can say what concepts must be researched, what mechanism is
being compared, and which old-world/new-world bridge would keep the scenario
legible.

The [reuse boundary](docs/adoption/reuse-boundary.md) defines this advisory
grounding contract, certification and source-custody limits, attribution rules,
and the required downstream adoption record.

### Editing a guide

Edit the Markdown file in its subject directory. Keep supporting links, inline
citations and the [reference list](.mkdocs/references.json) together. When
adding a catalog entry, include its Dewey assignment and reading links in the
wave records under `context/waves/`. Search and browse use those files directly.

PROOF copies, MDCROP views, MDPORT packs and FLETCH registries are optional
local exports. Skip them for ordinary edits. The
[migration notes](docs/adoption/reuse-boundary.md#using-the-markdown-source)
explain how to cite a revision and locate older exports.

---

## Review System

Guides are reviewed with inline `@editor` HTML comments that are grep-able as a live dashboard:

```bash
grep -rn "@editor"         # all outstanding issues
grep -rn "@editor\[.*P1"   # blocking issues only
```

Types: `stub` · `structure` · `audience` · `diagram` · `bridge` · `content`. Priorities: `P1` (blocking) · `P2` (degrades) · `P3` (polish). Workflow and examples in [`CLAUDE.md`](CLAUDE.md).

---

## How This Was Made

The first edition began in February 2026 with about 2,170 files across 217
directories. The author directed the structure, style, audience and scope.
AI assisted with drafting, review and revision. [`HISTORY.md`](HISTORY.md)
records that work, and the [foreword](FOREWORD.md) explains the philosophy.

The [expansion plan](context/waves/road-to-10000/PLAN.md) is complete at
10,000 guides. Ongoing editorial work focuses on corrections, source access,
and Dewey assignments that still use a directory default. The
[coverage report](context/waves/road-to-10000/COVERAGE-AT-10000.md) records
the remaining cases and how to verify the catalog after edits.

---

## License

MAXIM uses [split licensing](LICENSE.md):

- encyclopedia content is CC BY-NC 4.0, allowing attributed noncommercial
  copying, translation, and adaptation;
- software and executable scripts are MIT licensed; and
- commercial use of the encyclopedia content requires separate written
  permission from Gio Della-Libera.

Versions previously distributed under CC BY-SA 4.0 remain available under
that license. The most durable backup is the number of copies in the number of
hands in the number of places. Make more.

[Open the MAXIM workflow](https://giodl73-repo.github.io/NETWORK/journeys.html#maxim). Search for a topic, open a library entry, and trace its references.
