---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/soil-science/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/soil-science/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:soil-science:overview
kind: guide
module: soil-science
section: soil-science
title: Soil Science - Pedology, Chemistry, Biology, and Management: The Full Landscape
status: source-custody
source_custody: partial
current_path: soil-science/00-OVERVIEW.md
canonical_path: soil-science/00-OVERVIEW.md
backsource_ids: [proof-backfill:soil-science:00-overview, git-history:soil-science:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Soil Science — Pedology, Chemistry, Biology, and Management: The Full Landscape

## The Big Picture

Soil is the thin interface between rock and life — the "critical zone" where geology, biology, chemistry, and hydrology intersect. It is not dirt. It is a structured, living system that supports >95% of terrestrial food production, stores more carbon than all living vegetation plus the atmosphere combined, and filters the water supply for billions of people.

```
+----------------------------------------------------------------------+
|                    SOIL SCIENCE LANDSCAPE                            |
+----------------------------------------------------------------------+
|                                                                      |
|  PEDOLOGY               SOIL PHYSICS           SOIL CHEMISTRY        |
|  +-----------+          +----------+           +----------+          |
|  | Formation |          | Texture  |           | CEC      |          |
|  | Horizons  |  <---->  | Structure|  <---->   | pH       |          |
|  | CLORPT    |          | Porosity |           | Nutrients|          |
|  | Taxonomy  |          | Water    |           | Redox    |          |
|  +-----------+          +----------+           +----------+          |
|        |                     |                      |                |
|        v                     v                      v                |
|  SOIL BIOLOGY          NUTRIENT CYCLING       EROSION/DEGRADATION    |
|  +-----------+          +----------+           +----------+          |
|  | Bacteria  |          | N cycle  |           | USLE     |          |
|  | Fungi     |          | P cycle  |           | Saliniz. |          |
|  | Mycorrhiza|          | C cycling|           | Compact. |          |
|  | Food web  |          | Fixation |           | Desertif.|          |
|  +-----------+          +----------+           +----------+          |
|                                                                      |
|  SOIL MANAGEMENT:  Tillage systems, cover crops, biochar, C seq.    |
|                                                                      |
+----------------------------------------------------------------------+
```

---

## The Critical Zone Concept

The critical zone is the thin layer from vegetation canopy to the base of fresh groundwater circulation — the zone where rock, soil, water, air, and living organisms interact to regulate Earth's surface environment.

```
CRITICAL ZONE ARCHITECTURE:

  ABOVE GROUND BIOMASS
  ─────────────────────────────────────────────────────
  LITTER / ORGANIC HORIZON (O)  : 0–5 cm
  TOPSOIL (A horizon)           : 0–30 cm      <-- most biologically active
  SUBSOIL (B horizon)           : 30–100 cm    <-- accumulation zone
  WEATHERED PARENT MATERIAL (C) : 0.5–5 m      <-- active weathering front
  SAPROLITE (partially weathered): up to 10–30 m
  FRESH BEDROCK (R)             :              <-- ultimate mineral source
  ─────────────────────────────────────────────────────
  GROUNDWATER ZONE               : depth variable

  KEY RATES:
  Soil formation: ~0.01–0.1 mm/yr (most soils) to ~1 mm/yr (young volcanic)
  Soil erosion (unprotected cultivated): ~1–10 mm/yr
  --> Most agricultural soils are losing soil faster than it forms
  Biological activity: concentrated in top 15–30 cm
```

---

## Soil Formation Factors (CLORPT)

Climate, organisms, relief, parent material, and time interact as a soil
profile develops. A change in one factor can produce a different soil
even when the others are similar [@nrcsSoilFormation, Soil Formation].

Hans Jenny's state factor model (1941): soil = f(climate, organisms, relief, parent material, time)

```
  CLORPT FACTORS:

  C = CLIMATE
      Temperature: controls weathering rates, organic matter decomposition
      Precipitation: drives leaching, clay formation, CaCO3 movement
      P/PET ratio: humid vs. arid soil development trajectories

  L = ORGANISMS
      Plants: litter input, root exudates, bioturbation
      Animals: earthworms, insects, burrowing mammals (pedoturbation)
      Microbes: organic matter decomposition, N fixation, weathering

  O = RELIEF (topography)
      Slope aspect: N vs. S facing = different moisture, temperature, vegetation
      Slope position: summit, backslope, footslope (catena concept)
      Drainage: convergent hollows accumulate water; ridges shed water

  R = PARENT MATERIAL
      Mineralogy: granite vs. limestone vs. basalt vs. glacial till
      Texture: sandstone vs. shale vs. loess
      Determines CEC, pH, nutrient suite, texture baseline

  P = TIME
      Young soils (< 1,000 yr): dominated by parent material character
      Mature soils (10,000–100,000 yr): leaching + weathering evident
      Old soils (> 1 Myr): highly weathered; oxisols/ultisols
      Most agricultural soils: 10,000–100,000 yr since glaciation
```

---

## Domain Map

### Domain 1 — Soil Formation (Guide 01)

Weathering types, parent materials, time scales, and the CLORPT framework in detail.

### Domain 2 — Soil Horizons and Classification (Guide 02)

The 12 USDA Soil Taxonomy orders, master horizons (O/A/E/B/C/R), pedon concept, catena.

```
TYPICAL SOIL PROFILE (temperate deciduous forest, Alfisol):

  O  0–3 cm     Litter + partially decomposed organic matter
  A  3–20 cm    Dark topsoil; high organic matter; biologically active
  E  20–30 cm   Eluviation horizon; leached of Fe, Al, clay
  Bt 30–80 cm   Argillic (clay accumulation) B horizon
  C  80–150 cm  Slightly weathered parent material
  R  >150 cm    Bedrock
```

### Domain 3 — Texture and Structure (Guide 03)

USDA texture triangle, aggregate types, aggregate stability, tillage effects.

### Domain 4 — Soil Chemistry (Guide 04)

CEC, pH effects on nutrient availability, Al toxicity, liming, redox chemistry.

### Domain 5 — Soil Microbiology (Guide 05)

Soil food web from bacteria through nematodes and arthropods; mycorrhizal types.

### Domain 6 — Nutrient Cycling (Guide 06)

N fixation, nitrification, denitrification; P sorption isotherms; Liebig's law.

### Domain 7 — Soil Water (Guide 07)

Field capacity, permanent wilting point, plant available water; Darcy's law.

### Domain 8 — Erosion and Degradation (Guide 08)

USLE/RUSLE, wind erosion, salinization, compaction, desertification.

### Domain 9 — Soil Management (Guide 09)

Tillage spectrum, cover crops, biochar, 4 per 1000 carbon sequestration initiative.

---

## Numbers Worth Knowing

| Metric | Value | Context |
|--------|-------|---------|
| Global soil carbon stock (to 1 m depth) | ~1,500 Gt C | ~2× atmospheric CO2 carbon |
| Global soil carbon stock (to 2 m depth) | ~2,400 Gt C | Includes deep mineral-bound C |
| Soil organic carbon (top 30 cm) | ~700 Gt C | Most biologically active fraction |
| Bacterial cells per gram of soil | 10⁸–10⁹ cells | More bacteria in teaspoon of soil than people on Earth |
| Fungal hyphae per gram of soil | ~100–200 m | Vast hyphal network |
| Earthworm cast production | 10–40 tonnes/ha/yr | Most productive agricultural soils |
| Rate of topsoil loss (global cultivated) | ~10–40 t/ha/yr | T factor in RUSLE |
| Time to form 1 cm of soil | ~100–1,000 yr | Context: erosion removes 1 cm in 1–10 yr under cultivation |
| Global degraded land | ~2 billion ha | ~1/3 of cultivated land area |
| Soil biodiversity | >10,000 species per 10 g sample | Most species undescribed |

---

## Soil Classification Overview

```
USDA SOIL TAXONOMY — 12 ORDERS (by formation environment):

  GELISOLS:     Permafrost within 2 m; Arctic, Antarctic, high altitude
  HISTOSOLS:    Organic soils (>30 cm organic material); peat bogs, fens
  SPODOSOLS:    Highly leached; acid; Bhs horizon; boreal forest; podzols
  OXISOLS:      Highly weathered; low CEC; Fe/Al oxides; humid tropics
  VERTISOLS:    High shrink-swell clays; crack when dry; black cotton soils
  ARIDISOLS:    Dry; evaporation > precipitation; CaCO3 accumulation
  ULTISOLS:     Heavily leached subtropical; argillic horizon; humid SE USA
  MOLLISOLS:    Thick dark mollic epipedon; grassland; high fertility (corn belt)
  ALFISOLS:     Moderate leaching; argillic horizon; temperate forest; fertile
  INCEPTISOLS:  Young, weakly developed; arctic to tropics; diverse
  ENTISOLS:     Minimal development; young; alluvium, dunes, steep slopes
  ANDISOLS:     Volcanic parent material; high P retention; low bulk density
```

---

## Guide Sequence

| Guide | Topic | Key Concepts |
|-------|-------|--------------|
| 01-SOIL-FORMATION | CLORPT, weathering, time | Physical/chemical/biological weathering; soil age |
| 02-SOIL-HORIZONS | Profile, taxonomy | O/A/E/B/C/R horizons; 12 USDA orders; catena |
| 03-TEXTURE-STRUCTURE | Physical properties | Texture triangle; aggregate types; porosity |
| 04-SOIL-CHEMISTRY | Chemical properties | CEC, pH, Al toxicity, redox, nutrient availability |
| 05-SOIL-MICROBIOLOGY | Biological community | Bacteria, fungi, mycorrhizae, soil food web |
| 06-NUTRIENT-CYCLING | Biogeochemical loops | N fixation, P sorption, Liebig's law |
| 07-SOIL-WATER | Hydraulics | Field capacity, wilting point, Darcy's law |
| 08-EROSION-DEGRADATION | Land degradation | USLE, salinization, compaction, desertification |
| 09-SOIL-MANAGEMENT | Agricultural practices | Tillage, cover crops, biochar, carbon sequestration |

---

## Common Confusion Points

**Soil organic matter (SOM) and soil organic carbon (SOC) are not the same.**
SOM = all organic compounds in soil; SOC is the carbon fraction. Convention: SOC × 1.72 ≈ SOM (based on assumption that organic matter is ~58% carbon). Modern soil carbon assessments report SOC in Mg C/ha or kg C/m².

**"Dirt" and "soil" are different.**
Dirt is displaced soil — soil out of context, in the wrong place. Soil is a structured, living system with specific horizon development and ecological function. The distinction matters for management: disturbed soil (subsoil exposed by construction) has none of the functional properties of topsoil.

**CEC is not the same as nutrient content.**
High CEC means high capacity to hold cation nutrients (Ca2+, Mg2+, K+, NH4+); it does not mean those nutrients are present. A high-CEC soil can be nutrient-deficient. CEC is a structural property; nutrient content requires separate measurement.

**"Degraded soil" often looks identical to healthy soil on the surface.**
Compaction, P depletion, salinization, and organic matter loss are largely invisible from surface appearance. Full assessment requires horizon examination, laboratory analysis, and biological characterization.
