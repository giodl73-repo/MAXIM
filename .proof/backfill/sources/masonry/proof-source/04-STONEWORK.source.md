---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-STONEWORK.md or promote .proof/backfill/sources/masonry/proof-source/04-STONEWORK.source.md after review"
proof_original: "04-STONEWORK.md"
proof_repair_command: "proof backfill 04-STONEWORK.md --output-source .proof/backfill/sources/masonry/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:masonry:stonework
kind: guide
module: masonry
section: masonry
title: Stonework: Ashlar, Rubble, Dry-Stone, and Quarrying
status: source-custody
source_custody: partial
current_path: masonry/04-STONEWORK.md
canonical_path: masonry/04-STONEWORK.md
backsource_ids: [proof-backfill:masonry:04-stonework, git-history:masonry:04-stonework]
concepts: [stonework]
root_concepts: [stonework]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Stonework: Ashlar, Rubble, Dry-Stone, and Quarrying

## The Big Picture

Stone masonry spans an enormous range: from highly engineered, precision-cut ashlar in classical temples to unmodified field stone piled dry in a pasture wall. The structural principles remain the same (compression, interlocking, gravity), but the skill and tooling required vary by an order of magnitude.

```
STONE MASONRY CLASSIFICATION
=============================

  BY UNIT DRESSING:
  ┌─────────────────────────────────────────────────────────────────┐
  │  ASHLAR (dressed)                                               │
  │  ├── Coursed ashlar: cut to equal height courses                │
  │  ├── Random coursed: cut, but courses vary in height            │
  │  └── Random rubble (semi-dressed): irregular faces, dressed     │
  │                                     edges only                  │
  │                                                                 │
  │  RUBBLE (undressed or minimally dressed)                        │
  │  ├── Coursed rubble: uncut stones laid in approximate courses   │
  │  └── Random rubble: no courses, stones as found                 │
  │                                                                 │
  │  DRY-STONE (no mortar)                                          │
  │  ├── Dry-stone wall (agricultural boundary)                     │
  │  └── Cyclopean masonry (prehistoric large blocks)               │
  └─────────────────────────────────────────────────────────────────┘

  PRECISION SPECTRUM:
  Cyclopean  →  Random Rubble  →  Coursed Rubble  →  Random Coursed  →  Coursed Ashlar
  (fit by    →  (unmodified)   →  (approximate    →  (dressed but    →  (cut to exact
   gravity)                        courses)           not uniform)        dimension)
  ←──────────────────────────────────────────────────────────────────────────────────→
  Primitive                                                                 Precision
```

---

## Ashlar Masonry

Ashlar masonry uses accurately dressed stone blocks, usually with thin and regular joints [@mas-scotland-stone].

Ashlar means stone cut and dressed to specified dimensions. The face is smooth (sawn or tooled), the bed and joints are flat (true plane contact), allowing tight joints and predictable structural behavior.

```
ASHLAR CLASSIFICATION
======================

  COURSED ASHLAR:
    All stones in a course are the same height; courses may vary
    in height between courses.

  RANDOM COURSED ASHLAR:
    Stones cut and dressed; courses vary in height (e.g., alternating
    8" and 6" course heights), but each course is consistent within
    its own height range.

  RANDOM ASHLAR (non-coursed):
    No horizontal courses; dressed faces, flat beds, random layout.
    Stones placed wherever they fit.
```

### Ashlar Joint Widths

| Type | Joint Width | Mortar |
|------|------------|--------|
| Fine ashlar | 1/16" – 1/8" | Thin-set or near-dry lime paste |
| Normal ashlar | 3/8" – 1/2" | Standard Type N or S |
| Rubble pointing | 1/2" – 1" | Type N or NHL |
| Dry-stone | None | None |

Greek classical ashlar (Parthenon, c. 432 BCE) used zero-mortar construction with bronze cramps. Joint tolerances in the 1/100" range have been measured archaeologically.

---

## Rubble Masonry

Rubble uses stone that has not been precision-cut. The mason selects and fits stones from available material, shaping minimally with a hammer.

```
RUBBLE MASONRY TYPES
=====================

  RANDOM RUBBLE (uncoursed):
    No courses; stones placed as they fit. Most rubble work.

  COURSED RUBBLE:
    Rubble stones laid in approximate horizontal lifts; roughly
    coursed every 4–6 inches with leveling stones as needed.
```

---

## Dry-Stone Wall Construction

Dry-stone walls use no mortar. Stability comes entirely from gravity, friction, and careful stone selection and placement. A properly built dry-stone wall can last centuries; a poorly built one fails in one winter.

```
DRY-STONE WALL ANATOMY
=======================

  CROSS-SECTION:
  ┌─────────────────────────────────────────────────────────────────┐
  │                    COPING STONES (cap)                          │
  │  ///////////////////////////////////////////////////            │
  │  ┌──────────────────────────────────────────────┐               │
  │  │          THROUGH-STONE (tie stone)           │              │
  │  │  ┌──────┬───────────────────────┬───────┐   │              │
  │  │  │FACE  │   HEARTING (fill)     │ FACE  │   │              │
  │  │  │STONES│  (smaller stones,     │STONES │   │              │
  │  │  │      │   packed tight)       │       │   │              │
  │  │  └──────┴───────────────────────┴───────┘   │              │
  │  │          THROUGH-STONE                       │              │
  │  │  ┌──────┬───────────────────────┬───────┐   │              │
  │  │  │FACE  │   HEARTING            │ FACE  │   │              │
  │  │  └──────┴───────────────────────┴───────┘   │              │
  │  └──────────────────────────────────────────────┘              │
  │                    FOUNDATION COURSE                            │
  └─────────────────────────────────────────────────────────────────┘

  KEY ELEMENTS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  BATTER: Wall leans slightly inward on both faces                │
  │    Typical: 1" in 2 feet (1:24) per face                         │
  │    Purpose: Lowers center of gravity, increases stability        │
  │                                                                  │
  │  THROUGH-STONE (bond stone, tie stone):                          │
  │    Spans full wall width at intervals                            │
  │    Frequency: Every 3–4 sq ft of face area                       │
  │    Critical: Without through-stones, two separate stacks form    │
  │                                                                  │
  │  HEARTING:                                                       │
  │    Small stones filling the core between face stones             │
  │    Must be packed tight — loose hearting compresses/settles      │
  │                                                                  │
  │  COPING:                                                         │
  │    Top course: flat or rounded stones protecting joint from rain │
  │    Often set on edge (pitching stones) or large flat slabs       │
  └──────────────────────────────────────────────────────────────────┘
```

### Dry-Stone Principles

1. **Two-over-one, one-over-two**: Each stone must be supported by two stones below it, covering the joint between them. Same principle as running bond in mortared masonry.

2. **Long stone runs deep**: The deeper a stone extends into the wall, the more it contributes to stability. Shallow stones slide out; deep stones lock in.

3. **Rising joints kill walls**: A continuous vertical joint running up the wall face is a fracture plane waiting to happen. Stagger all joints.

4. **Fill voids**: Air pockets in the hearting allow stone migration under load. Pack all voids with small chips.

5. **Best stone at base**: The largest, flattest stones go in the foundation course. They distribute load and resist heaving.

---

## Cyclopean Masonry

Cyclopean masonry uses massive stone blocks (typically 5–50+ tons) fitted together without mortar and without scaffolding as commonly understood.

```
CYCLOPEAN EXAMPLES
==================

  MYCENAE (Treasury of Atreus, 1250 BCE):
   ├── Lintel stone: 120 tons
   ├── Corbelled vault: each course projects slightly inward
   └── No mortar: precision fitting + massive weight

  INCA SACSAYHUAMAN (Cusco, Peru, 1440s CE):
   ├── Some blocks: 100–300+ tons
   ├── Fitting tolerance: 0.0004" (1/100 mm) in some joints
   ├── No mortar — polyhedral (multi-face) fitting resists seismic
   └── SEISMIC INSIGHT: Polyhedral joints allow micro-movement then
       re-seat — vastly superior to mortared work in earthquakes

  STONEHENGE (3000–1500 BCE):
   ├── Sarsen stones: up to 25 tons, transported 25 miles
   ├── Mortise-and-tenon joints in horizontal lintels
   └── Astronomical alignment — not purely structural

  WHY CYCLOPEAN SURVIVES EARTHQUAKES:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Mortared masonry: rigid assembly → seismic force = shear →      │
  │    joints crack at mortar → catastrophic failure                 │
  │                                                                  │
  │  Cyclopean masonry: blocks rock and reseat on polyhedral fits →  │
  │    absorbs seismic energy in friction → reseat by gravity →      │
  │    survives 8.0+ earthquakes that destroy modern buildings       │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Quarrying and Stone Dressing

```
QUARRYING PROCESS
==================

  CHANNEL DRILLING (diamond wire or drill-and-blast):
  Rock face → Drill holes → Insert wire saw or wedge → Extract block

  PLUG-AND-FEATHER (traditional):
  ┌──────────────────────────────────────────────────────────────────┐
  │  1. Drill line of holes along desired break plane                │
  │  2. Insert steel "feathers" (half-round channels) in each hole   │
  │  3. Drive steel "plug" between feathers with hammer              │
  │  4. Progressive tightening opens controlled fracture             │
  │  5. Stone splits cleanly along natural grain or bedding plane    │
  └──────────────────────────────────────────────────────────────────┘

STONE DRESSING FINISHES
========================

  QUARRY-SAWN: Smooth flat face from diamond saw
   Use: Interior flooring, wall cladding

  HONED: Ground to uniform matte finish
   Use: Interior floors, moderate-polished walls

  POLISHED: High-gloss buffed surface
   Use: Interior only — polished limestone slippery when wet

  RUBBED: Wet-rubbed with carborundum block
   Use: Smooth but non-reflective exterior finish

  BUSH-HAMMERED: Mechanical impact texturing
   Use: Exterior — non-slip, good weathering character

  FLAMED (thermal): High-heat torch followed by water quench
   Use: Granite and hard stone — crystalline surface rupture
   Appearance: Rough, textured — high coefficient of friction

  SPLIT-FACE: Rock-faced, no dressing — quarry split only
   Use: Rustic aesthetic, CMU split-face blocks

  DRAFTED MARGIN: Smooth borders + rock-face center
   Use: Traditional building stone character
```

---

## Dimensional Stone Specification

When specifying stone for a project, the key parameters are:

| Parameter | What to Specify | Why |
|-----------|-----------------|-----|
| Stone type | Specific quarry + geological formation | Same "granite" from different quarries varies enormously |
| ASTM classification | C568 (limestone), C615 (granite), C616 (sandstone), C503 (marble) | Minimum strength/absorption |
| Finish | As above table | Determines appearance and slip resistance |
| Thickness | Nominal + tolerance (±1/16" for cut stone) | Structural vs. veneer implications |
| Anchoring | Mechanical (pin + clip) vs. adhesive | Exterior requires mechanical anchors |
| Bedding plane | Natural bed vs. face bed | Critical for sedimentary stone |
| Calibration | Thickness tolerance (±1mm for interior tile) | Flat floor or wall system |

---

## Cross-References

- `01-MASONRY-UNITS.md` compares stone with brick, CMU, adobe, and terra cotta.
- `02-MORTAR-GROUT.md` explains bedding and pointing compatibility.
- `06-ARCHES-VAULTS.md` extends stonework into compression structures.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Classical facade | Coursed ashlar in limestone or granite | Ashlar/rubble describes dressing, not stone species. |
| Rustic exterior wall | Random coursed ashlar or coursed rubble | Irregular appearance still needs drainage and stable bearing. |
| Agricultural boundary wall | Dry-stone local field stone | Through-stones and hearting make it one wall, not two faces. |
| Mortarless retaining wall | Dry-stone with batter, about 1 inch per 2 feet per face | Failure often starts inside as hearting settles. |
| Historic stone in seismic zone | Analyze cyclopean joints and existing dry-stone behavior | Do not add mortar to historic dry-stone without understanding movement. |
| Interior stone flooring | Polished granite or marble with slip check | Marble is usually an interior material unless thickness/detailing justify exterior exposure. |
| Exterior plaza paving | Flamed or bush-hammered granite | Texture and drainage matter as much as compressive strength. |
| Historic restoration | Match quarry, finish, and bedding orientation | Sedimentary stone must be bedded on natural bed outdoors. |

---

## Common Confusion Points

**Ashlar vs. rubble is about dressing, not stone type.** Limestone can be either ashlar or rubble. Granite can be either ashlar or rubble. The distinction is whether the stone has been precision-cut and dressed to dimension.

**Dry-stone walls fail from the inside.** The hearting (core fill) settles over decades, especially if not tightly packed. The face stones then have no interior support and eventually tilt outward. Rebuild from the top down — replace hearting, reset face stones, repack coping.

**Bedding plane is critical for sedimentary stone.** Limestone and sandstone have distinct horizontal lamination from deposition. If a stone is face-bedded (lamination running vertically), freeze-thaw water penetrates between laminae and pops the face off. Always specify "bed on natural bed" for sedimentary stone in exterior work.

**Marble fails outdoors.** Marble absorbs moisture (anisotropic thermal and moisture expansion) and warps. Thin marble panels (under 1.5" thick) in exterior applications have failed spectacularly (Amoco Building, Chicago — replaced entirely in 1990 after only 16 years). Use for interior only or accept heavy panel thicknesses.

**Through-stones are not decorative.** In a dry-stone wall, through-stones (spanning full width) are the structural elements that tie the two faces together. A wall without them is two separate faces leaning on each other, not one wall. The appearance of through-stone ends on the face is a functional indicator of quality construction.

## Reading a masonry wall

- [Small shells between the stones at St. Augustine](SMALL-SHELLS-BETWEEN-THE-STONES-AT-ST-AUGUSTINE.md) · What jobs did shell perform in the masonry of the covered-way wall at Castillo de San Marcos?
