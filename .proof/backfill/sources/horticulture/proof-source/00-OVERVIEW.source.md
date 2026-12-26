---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/horticulture/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/horticulture/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:horticulture:overview
kind: guide
module: horticulture
section: horticulture
title: Horticulture - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: horticulture/00-OVERVIEW.md
canonical_path: horticulture/00-OVERVIEW.md
backsource_ids: [proof-backfill:horticulture:00-overview, git-history:horticulture:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Horticulture — Landscape and Taxonomy

## The Big Picture

Horticulture includes the production and improvement of fruits, vegetables, herbs, flowers, and ornamental plants [@ashs-horticulture].

Horticulture is the science and practice of growing plants for human use and enjoyment — at a scale smaller and more diverse than agriculture, but more intensive and technically demanding per unit area.

```
HORTICULTURE vs AGRICULTURE DISTINCTION:

  AGRICULTURE
  +----------------------------------+
  | Field crops: grain, oilseed, hay |
  | Large-scale, extensive           |
  | Commodity production             |
  | Mechanized, low labor/acre       |
  | Few species per farm             |
  | Long shelf life (grain)          |
  | Price-taker (commodity market)   |
  +----------------------------------+

  HORTICULTURE
  +----------------------------------+
  | Fruits, vegetables, flowers,     |
  | ornamentals, nursery stock       |
  | Intensive, high-value per acre   |
  | High labor/acre, skilled work    |
  | Many species per operation       |
  | Perishable (hours to weeks)      |
  | Price-maker (direct market)      |
  +----------------------------------+
                        |
                        v
               SHARED BIOLOGY:
               Both are applied plant science.
               Photosynthesis, transpiration, nutrient cycling,
               soil microbiology — same mechanisms.
               Horticulture applies them at finer precision,
               higher inputs, higher outputs per area.
```

---

## Horticulture Subsectors

```
HORTICULTURE
├── POMOLOGY (fruit science)
│   Apples, pears, stone fruits, citrus, tropical fruits
│   Focus: rootstock/scion relationships, training systems,
│          harvest timing, post-harvest physiology
│
├── OLERICULTURE (vegetable production)
│   Annuals and perennials grown for edible parts
│   Focus: succession planting, season extension, crop scheduling,
│          disease pressure management
│
├── FLORICULTURE (flower and ornamental plants)
│   Cut flowers, potted plants, bedding plants
│   Focus: floral quality, longevity, photoperiod control,
│          color break management (virus), global supply chains
│
├── LANDSCAPE HORTICULTURE / ORNAMENTAL
│   Woody ornamentals (trees, shrubs), groundcovers, perennials
│   Focus: urban heat island, stormwater management,
│          maintenance scheduling, IPM at civic scale
│
├── TURFGRASS SCIENCE
│   Athletic fields, golf courses, home lawns
│   Focus: wear tolerance, disease management, water use,
│          aesthetic uniformity under stress
│
└── ARBORICULTURE (tree care)
    Individual tree management in urban and parkland settings
    Focus: structural assessment, pruning for safety and health,
           soil management, root zone protection
```

---

## The Production Chain

```
+------------------+
| PROPAGATION      |
| Plant origin     |
+------------------+
  Seeds / cuttings / grafting / tissue culture
  This is where genetic material is multiplied

         |
         v
+------------------+
| GROWING          |
| Vegetative phase |
| to marketable    |
| state            |
+------------------+
  Field / greenhouse / container
  Soil management, irrigation, nutrition,
  pest management, climate control

         |
         v
+------------------+
| HARVEST          |
|                  |
|                  |
+------------------+
  Timing: maturity indices
  Method: hand vs. mechanical
  Quality grading at harvest

         |
         v
+------------------+
| POST-HARVEST     |
| Physiology       |
| and handling     |
+------------------+
  Cooling (field heat removal — critical for perishables)
  Atmosphere modification (CA storage)
  Transportation, packaging, quality maintenance

         |
         v
+------------------+
| RETAIL/MARKET    |
|                  |
|                  |
|                  |
+------------------+
  Direct (farmers market, CSA, u-pick)
  Wholesale to distribution
  Supermarket supply chain
  Export
```

---

## Plant Biology Fundamentals

These are the physical processes that all horticultural practice is managing:

### Photosynthesis

```
LIGHT REACTIONS (thylakoid membranes):
  Light energy + H₂O → ATP + NADPH + O₂
  Chlorophyll absorbs: red (660nm) and blue (450nm)
  Reflects: green (550nm) → that's why plants look green

CALVIN CYCLE (stroma):
  CO₂ + ATP + NADPH → glucose (C₆H₁₂O₆)
  RuBisCO: the enzyme that fixes CO₂ (most abundant enzyme on Earth)

  C3 plants: standard Calvin cycle
    (wheat, most vegetables, most trees)
    Photorespiration at high temp reduces efficiency
  C4 plants: CO₂ concentrating mechanism before Calvin cycle
    (corn, sugarcane, many tropical grasses)
    More efficient at high temp and light
  CAM plants: open stomata at night to fix CO₂
    (cacti, succulents, pineapple)
    Extreme water efficiency; slow growth

LIGHT SATURATION POINT:
  Most C3 crops saturate at ~1/3 of full sunlight.
  More light does not equal more photosynthesis beyond saturation.
  This is why shade crops exist and why full-sun specification matters.
```

### Transpiration

```
TRANSPIRATION (water movement through plant):
  Soil water → root uptake → xylem transport → leaf stomata → atmosphere
  Driven by: water potential gradient (soil > plant > air)

  FUNCTIONS:
  1. Nutrient delivery: minerals dissolved in water travel with it
  2. Cooling: evaporative cooling prevents leaf overheating
  3. Turgor: water pressure maintains cell rigidity (wilting = turgor loss)

  STOMATA: Guard cells open/close based on:
  - Light (open in light, close in dark)
  - CO₂ concentration (high CO₂ = close)
  - ABA (abscisic acid) — drought hormone triggers closure
  - Temperature and humidity

  VAPOR PRESSURE DEFICIT (VPD):
  VPD = pressure difference between air's water vapor content
        and the air's saturation point.
  High VPD (dry air) = high transpiration demand = stress if roots can't supply.
  Low VPD (humid air) = low transpiration = good for some crops, bad for others.
  Controlled environment horticulture (greenhouses, vertical farms) manages
  VPD as a primary control parameter.
```

### Meristems

```
MERISTEMS (growth tissue):
  Meristematic cells are undifferentiated; capable of cell division.
  All plant growth originates from meristems.

  APICAL MERISTEM: tip of shoot and root — extends length
  LATERAL MERISTEM (cambium): adds girth to stems/roots
  INTERCALARY MERISTEM: in grass blades — re-grows after mowing
  AXILLARY BUD: in leaf axils — develops into lateral shoot when apical
                dominance is removed (pruning triggers this)

  APICAL DOMINANCE:
  The apical meristem suppresses lateral buds via auxin (IAA) production.
  Remove the apex (by pruning or damage) → auxin production removed →
  lateral buds activate → bushy growth.
  This is why pruning a hedge makes it dense; pinching annuals makes them branchy.
```

### Dormancy

```
DORMANCY TYPES:
  Endodormancy (true dormancy): internal blocks to growth; requires specific
    conditions to break. Chilling requirement: accumulate hours below ~7°C.
    Peaches: 600–1100 chilling hours. Apple: 400–1700 hours (variety dependent).
    Climate change reducing chilling hours: significant problem for temperate fruit.

  Ecodormancy: external conditions too harsh (cold, dry) but plant would
    grow if conditions improved. Hardiness limits are ecodormancy in extreme.

  Seed dormancy: prevents germination at wrong time/place.
    Physical: seed coat impermeable (scarification required)
    Physiological: inhibitor compounds must be leached (stratification)
    Morphological: embryo must complete development (orchid seeds)
```

---

## Horticulture's Economic Scale

```
GLOBAL HORTICULTURE (approximate 2023):
  Vegetable production: ~1.1 billion tonnes/year
  Fruit production: ~950 million tonnes/year
  Ornamental horticulture: ~$60 billion global market
  Cut flowers: ~$10 billion global trade (Kenya, Netherlands, Colombia)

  US HORTICULTURE:
  Farm gate value: ~$50 billion/year (2022)
  Largest sectors: vegetables ($20B), fruits ($18B), nursery/greenhouse ($12B)
  Employment: ~1.5 million farm workers; 3+ million if supply chain included

  THE VALUE-PER-ACRE ADVANTAGE:
  Field corn: ~$700-1,000/acre gross revenue
  Processing tomatoes: ~$3,000-5,000/acre
  Fresh market strawberries: ~$15,000-25,000/acre
  Greenhouse cucumbers: ~$50,000-200,000+/acre
  The intensity gradient reflects labor, inputs, and perishability.
```

---

**Note on coverage**: Post-harvest physiology is represented in the Production Chain diagram above (the "Post-harvest physiology and handling" stage). A dedicated guide on post-harvest handling — CA storage atmospheres, ethylene management, cold chain design, wound healing and curing, and quality grading standards — would cover the economic zone that accounts for roughly as much value destruction as poor growing practice. The current guides (01–09) cover the production and design phases; post-harvest is a significant gap in this directory's coverage.

## Connection to Other Fields

```
HORTICULTURE CONNECTS TO:

  BOTANY (taxonomy, physiology, morphology)
    Horticulture = applied botany
    Understanding plant families predicts cultural requirements

  ECOLOGY (community dynamics, ecosystem services)
    Landscape design = managed ecology
    Native plant horticulture = ecological restoration

  GENETICS (plant breeding, biotechnology)
    New varieties: yield, disease resistance, quality
    GMO applications: Bt resistance, herbicide tolerance
    Marker-assisted selection: much faster than traditional breeding

  FOOD SCIENCE (post-harvest, nutrition)
    Post-harvest physiology: ethylene, respiration, cell wall degradation
    Nutritional quality: antioxidants, vitamins — affected by variety,
    production method, harvest timing, storage

  CHEMISTRY (pesticides, fertilizers, soil chemistry)
    IPM requires understanding pesticide MOA, resistance mechanisms
    Fertigation requires solution chemistry calculation

  ENGINEERING (greenhouse design, irrigation systems, machinery)
    Controlled environment agriculture = HVAC + lighting + nutrient delivery
    as an engineered system with feedback control
```

---

## Directory Map

| File | Topic |
|------|-------|
| 01-PLANT-PROPAGATION.md | Seeds, cuttings, layering, division — clonal vs. sexual |
| 02-GRAFTING.md | Rootstock/scion biology, grafting methods, incompatibility |
| 03-TISSUE-CULTURE.md | Micropropagation, totipotency, MS medium, acclimatization |
| 04-SOIL-SCIENCE.md | Texture, structure, pH, CEC, container media, compost |
| 05-NUTRITION-IRRIGATION.md | NPK + micronutrients, fertigation, ET-based scheduling |
| 06-IPM.md | Economic thresholds, biological control, resistance management |
| 07-PRUNING-TRAINING.md | Apical dominance, training systems, espalier, CODIT |
| 08-CONTROLLED-ENVIRONMENT.md | Greenhouses, hydroponics, vertical farming, climate computers |
| 09-LANDSCAPE-DESIGN.md | Design principles, plant selection, ecological landscape |

---

## Decision Cheat Sheet

| Question | Answer |
|----------|--------|
| Horticulture vs. agriculture? | Scale, diversity, perishability, intensity; same biology, different economics |
| What limits photosynthesis in most crops? | Light (below saturation), CO₂, temperature; water and nutrients at extremes |
| Why does pruning make plants bushier? | Removes apical dominance (auxin source) → lateral buds released |
| What is VPD and why does it matter? | Vapor pressure deficit = driving force for transpiration; managed in CEA |
| What is the production chain order? | Propagation → Growing → Harvest → Post-harvest → Market |
| Why are chilling hours important? | Many temperate fruit trees need cold exposure to break endodormancy before they will flower |
| What's the per-acre value of horticulture vs. field crops? | 5–100x higher for intensive horticulture; compensates for high labor/input cost |

---

## Common Confusion Points

**Horticulture includes both food and ornamentals**: the common assumption is that horticulture = vegetables. It also includes floriculture (flowers), arboriculture (trees), and turfgrass — all applied plant science.

**"Organic" is a production certification, not a biological category**: organic horticulture uses different input lists (no synthetic pesticides/fertilizers) but the underlying plant biology is identical. Many organic inputs are chemically complex (copper fungicides, pyrethrin) — "organic" does not mean simple or non-toxic.

**Post-harvest is as important as production**: fresh strawberries at 15°C deteriorate in hours; at 0°C they last 7–10 days. Temperature management from harvest to retail is responsible for 30–40% of fresh produce losses globally. Post-harvest physiology is a discipline with as much economic impact as growing practice.

**C3 vs. C4 matters for controlled environment design**: C4 plants (corn) have higher light saturation points and are less responsive to supplemental CO₂ enrichment. Most greenhouse crops are C3 and benefit significantly from elevated CO₂ (up to ~1,000ppm) in the growing environment.

See also [Botanic Garden Layouts and Collection Access](10-BOTANIC-GARDEN-LAYOUTS.md).

## Seasons in a vegetable garden

- [The brief darkness of white asparagus](THE-BRIEF-DARKNESS-OF-WHITE-ASPARAGUS.md) · Why would a gardener who grows white asparagus want the bed covered in spring and green in summer?
