---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 03-SEDIMENTARY-ROCKS.md or promote .proof/backfill/sources/geology/proof-source/03-SEDIMENTARY-ROCKS.source.md after review"
proof_original: "03-SEDIMENTARY-ROCKS.md"
proof_repair_command: "proof backfill 03-SEDIMENTARY-ROCKS.md --output-source .proof/backfill/sources/geology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:geology:sedimentary-rocks
kind: guide
module: geology
section: geology
title: Sedimentary Rocks - Stratigraphy, Steno, Depositional Environments
status: source-custody
source_custody: partial
current_path: geology/03-SEDIMENTARY-ROCKS.md
canonical_path: geology/03-SEDIMENTARY-ROCKS.md
backsource_ids: [proof-backfill:geology:03-sedimentary-rocks, git-history:geology:03-sedimentary-rocks]
concepts: [sedimentary, rocks]
root_concepts: [sedimentary, rocks]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Sedimentary Rocks — Stratigraphy, Steno, Depositional Environments

**Bridge — sedimentary stratigraphy as a version control log:** Each stratum is a commit: it records environmental state at a moment in time (grain size = energy, fossils = biota, chemistry = ocean composition), and the layer order gives a deterministic sequence. Unconformities are missing commits — either the record was never written (non-deposition) or was deleted (erosion); they are the geological equivalent of a `git rebase` that dropped commits, leaving the index and the log inconsistent. Angular unconformities are especially legible: the underlying strata were tilted (a branch diverged), eroded (commits overwritten), then new horizontal strata deposited on top (main branch continued). Fossils are tagged releases: index fossils with short stratigraphic ranges are version tags with precise timestamps, enabling correlation of the same "release" across widely separated outcrops. Lateral facies changes are the same feature behaving differently in different environments — same commit timestamp, different local state.

## The Big Picture

Sedimentary rocks cover ~75% of Earth's land surface but are only ~5% of the crust by volume (a thin veneer). They matter disproportionately because they contain: the fossil record, petroleum systems, groundwater aquifers, most economically mined coal, and the chemical evidence of past climates.

```
+---------------------------------------------------------------+
|              SEDIMENTARY ROCK FORMATION PATHWAY               |
|                                                               |
|  SOURCE ROCK  -->  WEATHERING  -->  EROSION  -->  TRANSPORT   |
|  (any rock)      (physical/         (rivers,       (water,    |
|                   chemical)          glaciers,      wind,     |
|                                      wind)          ice)      |
|                                                               |
|         --> DEPOSITION --> BURIAL --> DIAGENESIS --> ROCK     |
|             (sediment       (deep    (compaction,             |
|              accumulates)   burial)   cementation,            |
|                                       lithification)          |
|                                                               |
|  TIME SEAL: strata = pages of Earth's history book            |
+---------------------------------------------------------------+
```

---

## Weathering — Breaking Down Source Rock

### Physical (Mechanical) Weathering
- **Freeze-thaw** — water in cracks expands 9% on freezing → fractures rock
- **Pressure unloading (exfoliation)** — granite batholiths exposed by erosion → confining pressure removed → sheets spall off (Half Dome, Yosemite)
- **Abrasion** — river/glacier grinding; produces increasingly rounded, sorted particles
- **Thermal expansion** — day/night cycles crack desert rocks

### Chemical Weathering
```
PROCESS          REACTION                              VULNERABLE MINERALS
--------------   ------------------------------------   ---------------------
Hydrolysis       Feldspar + H₂O + CO₂ →               Feldspar, Pyroxene,
(dominant)       Clay minerals + dissolved ions         Olivine

Oxidation        Fe²⁺ → Fe³⁺ (rust)                   Iron-bearing minerals
                 2FeS₂ + 7O₂ + 2H₂O → 2FeSO₄ + 2H₂SO₄  (pyrite → acid)

Dissolution      CaCO₃ + CO₂ + H₂O → Ca²⁺ + 2HCO₃⁻  Carbonates (limestone,
(carbonation)                                          marble) → karst

Hydration        CaSO₄ + 2H₂O → CaSO₄·2H₂O           Anhydrite → Gypsum
```

**Weathering stability (field observation rule):** Bowen's series reversed = weathering resistance sequence. Quartz (last to crystallize) is most stable; olivine (first to crystallize) weathers first.

---

## Clastic Sedimentary Rocks — Grain Size Classification

On the Udden–Wentworth scale, sand spans approximately 0.063 to 2 mm. Grain size narrows the classification, while the rounding of gravel-size clasts distinguishes conglomerate from breccia [@earleClasticRocks].

**Wentworth scale** — particle size:

```
NAME         DIAMETER     SORTING     ROCK NAME
-----------  -----------  ----------  ------------------
Boulders     >256 mm      —           Conglomerate (rounded)
Cobbles      64–256 mm                Breccia (angular)
Pebbles      4–64 mm                  (gravel → conglomerate)
Granules     2–4 mm
Sand         0.063–2 mm   Good        Sandstone
             (0.25–0.5mm              (quartz dominant in mature)
              = medium)
Silt         0.004–0.063  Moderate    Siltstone / Loess
Clay         <0.004 mm    Any         Mudstone / Shale
                                      (most common sedimentary rock)
```

**Rounding and sorting as transport indicators:**
- Angular, poorly sorted → short transport (glacial till, rockfall)
- Rounded, well-sorted → long transport (eolian dune sand, beach sand)
- Rounding of quartz requires much more energy than rounding of feldspar

---

## Chemical and Biogenic Sedimentary Rocks

| Rock | Origin | Composition | Environment |
|------|--------|-------------|-------------|
| Limestone | Biochemical + chemical | CaCO₃ | Shallow warm marine |
| Chalk | Biogenic (coccoliths) | CaCO₃ | Pelagic (open ocean) |
| Dolomite | Diagenetic replacement | CaMg(CO₃)₂ | Restricted marine/burial |
| Chert | Biochemical (radiolaria/diatoms) | SiO₂ | Deep ocean, or hot spring |
| Rock salt (halite) | Evaporite | NaCl | Restricted basin evaporation |
| Gypsum | Evaporite | CaSO₄·2H₂O | Evaporite sequence |
| Coal | Biochemical | Organic carbon | Swamp/peat environment |
| Iron formation (BIF) | Chemical | Fe₂O₃/SiO₂ | Pre-2.5 Ga ocean (Proterozoic) |
| Phosphorite | Biochemical | Ca₅(PO₄)₃ | Upwelling zones |

**Evaporite sequence** — precipitation order as seawater evaporates (decreasing solubility):
CaCO₃ (calcite) → CaSO₄ (gypsum) → NaCl (halite) → KCl → MgSO₄

---

## Steno's Principles — The Foundation of Stratigraphy

Nicholas Steno (1669) established the logical basis for reading rock sequences:

```
PRINCIPLE                STATEMENT                      APPLICATION
--------------------     --------------------------     -------------------
Superposition           Younger rocks overlay          Bottom = oldest,
                        older rocks (undisturbed)       top = youngest

Original Horizontality  Sediments deposit              Tilted strata =
                        horizontally                    later deformation

Lateral Continuity      Strata extend in all           Correlate across
                        directions until thinning       canyons/outcrops
                        or hitting a barrier

Cross-cutting           Intruding feature is           Dikes, faults are
Relationships           younger than what it cuts      younger than cut rock

Inclusions              Fragments are older            Clast = older than
                        than their host                 the rock hosting it

Faunal Succession       (William Smith, 1799)          Index fossils define
(add-on to Steno)       Each layer has unique          time zones globally
                        fossil assemblage
```

---

## Depositional Environments

```
ENVIRONMENT      ENERGY    GRAIN SIZE     STRUCTURES           FOSSIL CONTENT
--------------   -------   -----------    ------------------   ---------------
Fluvial          High      Sand-gravel    Cross-beds,          Freshwater; rare
(river)                                   channels, cut-fill

Deltaic          Variable  Clay-sand      Pro-delta muds;      Marine + fresh;
                                          delta lobes          abundant

Beach/nearshore  High      Well-sorted    Planar cross-beds,   Marine; broken
                           sand           wave ripples         shells

Shelf (marine)   Moderate  Fine sand-silt Hummocky             Abundant marine
                                          cross-strat.         invertebrates

Deep marine      Low       Clay, turbidite Graded beds,        Pelagic; rare
(abyssal)                  sequences      Bouma sequences      bottom fauna

Eolian (desert)  High      Well-sorted    High-angle           Very rare
                           fine sand      cross-beds

Glacial          None      Unsorted       Massive/chaotic;     Rare; striated
                           (diamicton)    dropstones           clasts

Lacustrine       Low       Clay-silt      Laminated varves;    Freshwater;
(lake)                                    seasonal             good pollen

Reef             Variable  Boundstone     Bioherm mounds;      Abundant coral/
                                          cavities             invertebrates
```

**Facies** = a body of rock with distinct characteristics (lithology + fossils) deposited in a specific environment. Facies change laterally (facies belts) and vertically (facies sequences reflecting sea-level change).

---

## Diagenesis — From Sediment to Rock

```
BURIAL DEPTH    PROCESS              RESULT
------------    ------------------   ----------------------------
0–1 km          Compaction           Clay porosity: 80% → 30%
                Dewatering           Pore water expelled
                                     Soft sediment deformation

1–3 km          Cementation          Pore space filled by
                                     precipitated minerals
                                     (calcite, silica, iron oxide)
                                     Porosity: 30% → 5–15%

3–5 km          Dissolution          Pressure solution; grains
                                     dissolve at contacts

>5 km           Begins to            Transition to diagenesis →
                approach             low-grade metamorphism
                metamorphic          (zeolite facies)
                conditions
```

**Common cements and their implications:**
- **Calcite cement** — formed from marine pore water; limestones, some sandstones
- **Silica cement** — produces very hard, tough quartzite-like sandstones
- **Iron oxide cement** — red/brown staining in "red beds" (oxidizing conditions)
- **Pyrite framboids** — reducing (anoxic) burial conditions

---

## Petroleum Systems — Sedimentary Rocks as Energy Archive

```
PETROLEUM SYSTEM ELEMENTS

SOURCE ROCK:     Organic-rich shale, buried to "oil window"
                 Thermal maturity: Ro 0.6–1.3% (oil); 1.3–3% (gas)
                 Kerogen types: I (lacustrine), II (marine), III (terrestrial)

MIGRATION:       Primary: from source into carrier bed
                 Secondary: along carrier beds to trap

RESERVOIR:       Porous/permeable rock (sandstone, carbonate)
                 Key metrics: porosity (%), permeability (mD)

TRAP:            Structural: anticline, fault, salt dome
                 Stratigraphic: pinch-out, unconformity, reef

SEAL:            Low-permeability cap rock (shale, evaporite)

TIMING:          All must coincide — generation + migration +
                 trap formation + seal integrity
```

---

## Decision Cheat Sheet

| Field / Basin Question | Use This Diagnostic | Likely Interpretation |
|---|---|---|
| What was the transport energy? | Grain size | Gravel/sand = high energy; silt/clay = low energy or quiet-water settling |
| How far did sediment travel? | Rounding + sorting + mineral maturity | Rounded, well-sorted quartz sand = long reworking; angular, mixed clasts = short transport |
| Is this river, beach, desert, or deep marine? | Sedimentary structures + fossils | Cross-beds, ripples, graded beds, mud cracks, and fossil assemblages constrain environment |
| Is this a time marker or environment marker? | Fossils vs facies | Index fossils correlate age; facies diagnose depositional setting |
| Is a gap present in the record? | Unconformity geometry | Angular, erosional, or nonconformity surfaces mark missing time |
| Is it a carbonate system? | HCl reaction + fossils + texture | Limestone reacts strongly; dolomite weakly unless powdered; fossils imply biogenic carbonate |
| Is it an evaporite? | Crystal habit + basin context | Halite/gypsum imply restricted evaporation; do not rely on taste as a primary test |
| Could it be a reservoir rock? | Porosity + permeability + seal/source context | Sandstones and carbonates can store fluids only if pore network and trap timing work |
| Could it be a source rock? | Organic richness + anoxic laminations + maturity | Dark shale or carbonate mud can generate hydrocarbons only inside the thermal window |

---

## Cross-References

- [Minerals](01-MINERALS.md) explains the grains, cements, and chemical precipitates sedimentary rocks contain.
- [Geologic Time](07-GEOLOGIC-TIME.md) connects stratigraphy to relative dating and fossil succession.
- [Surficial Geology](09-SURFICIAL-GEOLOGY.md) supplies the active environments that create many sediments.

## Common Confusion Points

**Shale vs mudstone vs slate** — Shale is fissile (splits into thin sheets), mudstone is blocky non-fissile fine-grained rock. Both are clay-rich. Slate is metamorphosed shale (foliation develops). "Shale" in petroleum context often means any fine-grained source rock including mudrocks.

**Limestone vs dolomite** — Both are grey/white carbonates. HCl test: limestone fizzes vigorously (CaCO₃), dolomite weakly (CaMg(CO₃)₂) or only when powdered. Most dolomite is secondary — formed by replacement of limestone by Mg-rich fluids.

**Facies and time** — A facies is an environment indicator, not a time indicator. The same facies (e.g., beach sand) exists simultaneously at many ages. Fossils (biostratigraphy) constrain time; facies constrain environment.

**Coal rank** — Not all coal is equal. Peat → Lignite → Bituminous → Anthracite reflects increasing burial and temperature (increasing carbon %, decreasing moisture and volatiles). Anthracite is nearly pure carbon; peat is wet, brown, low-energy.

## Related field evidence and processes

- [Cross-bedding and paleocurrent directions](CROSS-BEDDING-AND-PALEOCURRENT-DIRECTIONS.md)

## Interpreting textures in a rock sample

- [Sorting and rounding in clastic sediments](SORTING-AND-ROUNDING-IN-CLASTIC-SEDIMENTS.md)
