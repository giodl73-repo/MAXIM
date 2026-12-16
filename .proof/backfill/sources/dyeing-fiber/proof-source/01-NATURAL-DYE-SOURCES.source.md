---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 01-NATURAL-DYE-SOURCES.md or promote .proof/backfill/sources/dyeing-fiber/proof-source/01-NATURAL-DYE-SOURCES.source.md after review"
proof_original: "01-NATURAL-DYE-SOURCES.md"
proof_repair_command: "proof backfill 01-NATURAL-DYE-SOURCES.md --output-source .proof/backfill/sources/dyeing-fiber/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:dyeing-fiber:natural-dye-sources
kind: guide
module: dyeing-fiber
section: dyeing-fiber
title: Natural Dye Sources: Plants, Insects, Lichens, Tannins
status: source-custody
source_custody: partial
current_path: dyeing-fiber/01-NATURAL-DYE-SOURCES.md
canonical_path: dyeing-fiber/01-NATURAL-DYE-SOURCES.md
backsource_ids: [proof-backfill:dyeing-fiber:01-natural-dye-sources, git-history:dyeing-fiber:01-natural-dye-sources]
concepts: [natural, dye, sources]
root_concepts: [natural, dye]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Natural Dye Sources: Plants, Insects, Lichens, Tannins

## The Big Picture

Natural dyes come from three kingdoms: plants (leaves, roots, bark, berries), animals (scale insects, shellfish), and fungi/lichens. The chemical taxonomy matters: the same dye class (e.g., indigoid) appears in unrelated organisms. What the dyer cares about is not botanical taxonomy but dye chemistry: which compounds produce which colors, with which mordants, with what fastness.

```
NATURAL DYE SOURCE TAXONOMY

  PLANTS
  |-- BLUE
  |   |-- Woad (Isatis tinctoria): leaves, Europe -- precursor indigo
  |   +-- Indigo (Indigofera tinctoria): leaves, tropical -- true indigo
  |       Polygonum (Persicaria tinctoria): leaves, Japan
  |       Lonchocarpus cyanescens (West Africa -- "African indigo")
  |-- RED/ORANGE
  |   |-- Madder (Rubia tinctorum): root -- alizarin, purpurin
  |   +-- Henna (Lawsonia inermis): leaves -- lawsone (no mordant needed)
  |-- YELLOW (most plant sources)
  |   |-- Weld (Reseda luteola): whole plant -- luteolin (highest lightfastness)
  |   |-- Onion skins: quercetin/kaempferol
  |   +-- Pomegranate rind, weld, dyer's chamomile
  |-- TANNINS (structural, mordanting-helper role)
      Oak gall, sumac, walnut, pomegranate rind, black tea

  ANIMALS
  |-- INSECTS
  |   |-- Cochineal (Dactylopius coccus): carminic acid -- red
  |   |-- Kermes (Kermes vermilio): kermesic acid -- pre-cochineal European red
  |   +-- Lac (Kerria lacca): laccaic acid -- red/purple
  +-- MOLLUSKS
      Murex snails (Murex brandaris, Bolinus brandaris): dibromoindigo -- Tyrian purple

  LICHENS
  |-- Orchil/Cudbear (Rocella, Ochrolechia): orcein -- purple, pH-sensitive
  +-- Litmus (Roccella, Lasallia): pH indicator origin

  MINERALS
  +-- Iron (ferrous sulfate, iron-rich water): tannate-iron complex -> grey/black
      Ochres (direct pigment, not mordant dye): iron oxides
```

---

## The Indigoid Dyes: Blue Chemistry

Indigofera and woad both provide precursors that can be oxidized to form indigotin, the water-insoluble blue colorant [@mfa-indigo].

### Woad (Isatis tinctoria)

Woad is a brassica (mustard family) native to Central Asia, cultivated throughout Europe for centuries as the primary blue dye. The blue comes not from a simple compound but from an indigo precursor:

```
WOAD CHEMISTRY

  Fresh leaf: isatan B (colorless glycoside) + small amounts indigo
              (Indigofera contains 10x more indigo than woad)

  FERMENTATION VAT PROCESS:
  1. Harvest leaves, pound to paste
  2. Dry to "woad balls" (couched woad)
  3. Rewet, ferment with stale urine (ammonia source) for weeks
  4. Hydrolysis of isatan B -> indoxyl (leuco form)
  5. Exposure to air -> oxidation -> indigo (blue)

  HISTORICAL NOTE: The color was never as intense as Indigofera indigo,
  which is why woad was displaced after Portuguese traders opened sea
  routes to India (~1500). However, woad was used as a "base" pre-dye
  for Saxon green and Lincoln green (woad + weld).
```

### True Indigo (Indigofera tinctoria)

The dominant blue dye plant globally, containing 0.2-0.8% indigo by dry weight:

```
INDIGO CHEMISTRY

  Indigofera leaves contain: indican (indoxyl-beta-D-glucoside)

  VAT REDUCTION (traditional and modern):
  1. Fermentation or alkaline reduction to leuco-indigo (indigo white)
     indigo (C16H10N2O2, MW 262) + 2H -> leuco-indigo (soluble, yellow-green)
  2. Fiber immersed in reduced vat (oxygen-free)
  3. Fiber removed, air-oxidized -> insoluble indigo precipitates IN fiber
  4. Repeat dipping for depth: each dip adds ~0.01% indigo by weight

  Chemical structure: bis-oxindole with central C=C bridge
  Color: characteristic blue (absorption peak ~620nm, reflects blue-indigo)
  Lightfastness: Blue Wool Scale 6-7 (excellent for natural dye)

  TRADITIONAL VATS:
    Bengal vat (India): Indigofera fresh leaves, slaked lime, water
    Japanese sukumo vat: composted Persicaria tinctoria leaves + wood ash lye
    West African vat: Indigofera, potash from burned banana stalks

  MODERN NATURAL DYE VAT:
    Iron vat: ferrous sulfate + lime (strongly alkaline, suitable for wool)
    Fructose/lime vat (1,2,3 vat): safest for beginners
    Spectrachrome vat: zinc-lime (faster, less safe)
```

---

## Madder (Rubia tinctorum): Red Chemistry

Madder root is the most historically important red dye plant. Cultivated extensively in France, Turkey, India, and Persia. The chemistry centers on two anthraquinone compounds:

```
MADDER CHEMISTRY

  ROOT CONTAINS:
    Alizarin (1,2-dihydroxyanthraquinone): primary red compound
    Purpurin (1,2,4-trihydroxyanthraquinone): orange modifier
    Pseudopurpurin: converts to purpurin on boiling

  ALIZARIN CHROMOPHORE:
    Anthraquinone core = benzene ring fused to two carbonyl groups
    Hydroxyl groups at positions 1,2 -> chelate metal mordants
    Al3+, Ca2+, Mg2+ complex -> range of reds
    Fe2+/Fe3+ complex -> purple-black (Turkey Red with iron)

  COLOR SHIFTS BY MORDANT:
    Alum mordant: bright red-orange (classic "madder red")
    Iron mordant: dark purple-brown (saddened, shifted)
    Copper mordant: brownish orange
    Tin mordant: bright scarlet (brighter than alum)
    Alum + chalk: brighter red (calcium modifies chelate)

  TURKEY RED (historical prestige red):
    Technique from Anatolia and Levant
    Process: oil pre-mordant (bull's oil, dung oil) + alum + madder
    Achieved extraordinary fastness on cotton (normally difficult to dye)
    Industrial secret guarded in 18th-century Europe
    Destroyed economically by synthetic alizarin (1869)
```

---

## Weld (Reseda luteola): Best Natural Yellow

Weld is the highest-lightfastness natural yellow dye. Historically called "dyer's weld" and used across Europe for yellow and, combined with woad, for Lincoln green:

```
WELD CHEMISTRY

  Primary compound: luteolin (5,7,3',4'-tetrahydroxyflavone)
  Secondary: apigenin, chrysoeriol

  FLAVONOID STRUCTURE:
    Two phenyl rings connected by a three-carbon bridge (C15 core)
    Multiple hydroxyl groups -> excellent metal chelation
    More hydroxyl groups than most flavonoids -> better mordant binding

  LIGHTFASTNESS:
    Blue Wool Scale 5-6 on alum mordant (best for natural yellows)
    Compare: onion skins (quercetin) BW 3-4; turmeric BW 1-2 (fugitive)

  COLOR:
    Alum mordant: clear bright yellow
    Iron mordant: greenish yellow (olive)
    Copper mordant: deeper yellow
    Alum + copper: khaki green

  LINCOLN GREEN = weld (yellow) + woad (blue)
    Robin Hood's color: achieved by double dyeing
    Woad first (blue), then weld over top (blue + yellow = green)
    or: indigo overdye on weld-dyed cloth
```

---

## Cochineal (Dactylopius coccus): The Insect Red

Cochineal is a scale insect living on prickly pear cactus (Opuntia) in Mexico and Peru. The Aztecs used it as a tribute dye. Spanish conquest (1521) gave Spain a monopoly on cochineal for over a century:

```
COCHINEAL BIOLOGY AND HARVEST

  Insect: Dactylopius coccus, female body (dried for dye)
  Host plant: Opuntia ficus-indica (prickly pear cactus)
  Yield: ~70,000 dried insects per kilogram of dye
  Alternative source: Carmine (E120) food colorant = same compound

  CARMINIC ACID (C22H20O13):
    Anthraquinone glycoside (glucose attached to anthraquinone)
    10% of dry insect body weight
    Very stable -- used in cosmetics (lipstick), food, pharmaceuticals

  COLOR BEHAVIOR:
    Acidic pH (<4): orange-red
    Neutral pH (~7): red-crimson
    Alkaline pH (>9): purple
    Iron modifier: grey-purple
    Tin modifier: brilliant scarlet (stannous chloride + cochineal = Venetian scarlet)
    This pH sensitivity is what makes the dyeing pH so critical

  ECONOMIC IMPORTANCE:
    Second most valuable export from New Spain after silver (16th-18th century)
    Destroyed kermes and madder markets in Europe
    Guarded as state secret -- Spaniards executed for revealing source plant/insect
    Synthetic alizarin (1869) and synthetic carmine eventually replaced it
    BUT carminic acid still used in cosmetics today -- "natural" red E120
```

---

## Kermes and Lac: Pre-Columbian European and Asian Reds

Before cochineal reached Europe, kermes was the prestige red:

```
KERMES (Kermes vermilio)
  Scale insect on kermes oak (Quercus coccifera), Mediterranean region
  Active compound: kermesic acid (anthraquinone, like carminic acid)
  Yield: ~20x LESS dye per gram than cochineal
  Color: deep red, slightly bluer than madder
  Historical use: "grain" or "scarlet grain" -- ground into powder
  Vermillion and crimson both derive etymologically from kermes/worm

LAC DYE (Kerria lacca / Laccifer lacca)
  Scale insect on Indian/SE Asian host trees
  Deposits lac resin (shellac) + laccaic acid dye
  Color: red to red-violet
  Mordants: alum = red; iron = purple-black
  Still used in India
```

---

## Tannins: The Mordant Helpers

Tannins are not primarily dye molecules but play a crucial structural role in dyeing plant (cellulose) fibers. They act as "pre-mordants":

```
TANNIN CHEMISTRY

  Hydrolyzable tannins: esters of gallic acid and glucose
    Oak galls (Quercus infectoria): 50-70% tannin -- highest concentration
    Sumac (Rhus coriaria): 15-25% tannin
    Pomegranate rind: 10-20% tannin

  Condensed tannins (proanthocyanidins): flavonoid polymers
    Quebracho bark, mimosa bark, chestnut -- used in leather tanning

  ROLE IN DYEING COTTON AND LINEN:
    Cellulose fibers lack -NH2 groups for metal mordant binding
    Tannin deposits on cellulose via hydrogen bonding
    Metal mordant (alum) then binds to tannin's hydroxyl groups
    Dye binds to metal ion

    SEQUENCE:
    1. Tannin bath: fiber + oak gall solution, 60°C, 1hr
    2. Alum mordant bath: fiber + alum, 80°C, 1hr
    3. Dye bath: mordanted fiber + dye, 80°C, 1hr

    Without tannin step: alum barely sticks to cotton
    With tannin: good uptake and fastness

  OAK GALL INK:
    Oak gall tannin + iron sulfate + gum arabic
    Reacts to form iron gallate = intensely black
    Standard manuscript ink in Europe from ~400 CE to ~1850
    The ink "bites" the parchment (hence: mordant)
```

---

## Cross-References

- `02-MORDANTING.md` explains how natural dyes bind to fibers.
- `03-DYE-CHEMISTRY.md` explains chromophores and color chemistry.
- `04-FIBER-PREPARATION.md` shows why fiber state controls dye uptake.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Durable blue | Indigofera vat process | No mordant is needed, but vat chemistry must be controlled. |
| Historic European blue | Woad vat process | Same indigo molecule, much weaker precursor yield than Indigofera. |
| Bright fast red on wool | Cochineal with alum | Carmine is an insect product, not a synthetic red. |
| Brilliant scarlet | Cochineal with tin | Tin can damage fiber and is a harsher historical route. |
| Earthy red-orange | Madder with alum | Madder is a root mixture; synthetic alizarin captured only part of its color. |
| Saddened dark purple/brown | Madder or tannin source with iron | Iron darkens but can embrittle fiber if overused. |
| Turkey Red cotton | Madder plus oil and alum sequence | The cotton process is a multi-stage technology, not just a dye choice. |
| Reliable natural yellow | Weld with alum | Weld is strong for natural yellow; turmeric is far more fugitive. |
| Easy quick yellow | Onion skins with alum | Convenience trades off against lightfastness. |
| Purple shift | Cochineal bath alkalized with soda ash | pH changes hue and can also stress some fibers. |
| Green | Weld yellow base overdyed with indigo | Natural green is usually layered, not a single green dye. |
| Grey-black | Tannin-rich bath plus iron sulfate | Tannin/iron blacks depend on both chemistry and fiber tolerance. |
| Cotton/linen color uptake | Tannin pre-mordant followed by alum | Cellulosic fibers need preparation before many natural dyes bind well. |

---

## Common Confusion Points

**Woad is not indigo, but produces indigo** -- Woad produces indigo through fermentation of its precursor compounds. The molecule is identical to Indigofera indigo. But woad leaves contain ~10x less indigo precursor than Indigofera, so woad vats are weaker and harder to maintain.

**Cochineal insects are killed by Spaniards, not the dye** -- The color is in the dried female body. The insects are killed (hot water immersion, hot air, steam) to stop fermentation. Ground dried insects = cochineal powder. This is why "carmine" in food/cosmetics is an insect product, not synthetic.

**Madder and alizarin are not synonyms** -- Madder is the root containing multiple compounds including alizarin. Synthetic alizarin (from 1869) was cheaper than growing madder but only reproduced one component. The full complexity of madder-dyed cloth (purpurin adds warmth and depth) was never exactly replicated synthetically.

**Turmeric looks great, fades fast** -- Curcumin (turmeric) has Blue Wool Scale 1-2 -- extremely fugitive. It photographs beautifully and is commonly used in craft tutorials because it is cheap and available, but it will visibly fade in months of light exposure.
