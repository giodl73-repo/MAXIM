---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-GLAZES.md or promote .proof/backfill/sources/ceramics/proof-source/04-GLAZES.source.md after review"
proof_original: "04-GLAZES.md"
proof_repair_command: "proof backfill 04-GLAZES.md --output-source .proof/backfill/sources/ceramics/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:ceramics:glazes
kind: guide
module: ceramics
section: ceramics
title: Glazes - Chemistry, Colorants, Surface Types, Firing Atmosphere
status: source-custody
source_custody: partial
current_path: ceramics/04-GLAZES.md
canonical_path: ceramics/04-GLAZES.md
backsource_ids: [proof-backfill:ceramics:04-glazes, git-history:ceramics:04-glazes]
concepts: [glazes]
root_concepts: [glazes]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Glazes — Chemistry, Colorants, Surface Types, Firing Atmosphere

## The Big Picture

A glaze is a layer of glass fused to a ceramic surface. The chemistry is silicate glass chemistry — the same family as window glass, optical fiber, and Pyrex — but formulated to melt at pottery temperatures and bond to the clay body.

**Silicate glass bridge:** All silicate glasses share the same network former — SiO₄ tetrahedra linked at corners into a disordered 3D network. Window glass (soda-lime: SiO₂ ~73%, Na₂O ~14%, CaO ~9%) and optical fiber (pure SiO₂ or GeO₂-doped) and ceramic glazes are variations on this same structural theme. The flux oxides (Na₂O, K₂O, CaO, MgO) break Si-O-Si linkages and lower the network's melting point. Alumina (Al₂O₃) is an intermediate oxide — it can enter the network as AlO₄ tetrahedra (when charge-balanced by alkalis) and stiffens the melt, raising viscosity. The glaze formulation problem is: choose fluxes and alumina ratios so the glass melts at kiln temperature, flows enough to level but not enough to run off, and then has a thermal expansion coefficient matched to the clay body. Mismatch in thermal expansion = crazing (glaze in tension, microcracks) or peeling (glaze in compression, pops off).

```
GLAZE STRUCTURE
===============

FIRED GLAZE CROSS-SECTION:
                   ┌───────────────────────────────┐
                   │ ATMOSPHERE / AIR              │
                   ├───────────────────────────────┤
                   │                               │
                   │    GLASS LAYER                │
                   │    (fused silicate + flux     │
                   │     + colorants)              │
                   │                               │
                   ├───────────────────────────────┤
                   │                               │
                   │    CLAY BODY                  │
                   │                               │
                   └───────────────────────────────┘
  Top interface: surface (gloss / matte / texture).
  Lower interface: clay-glaze interface (interdiffusion zone).

THREE REQUIRED COMPONENTS (Unity Molecular Formula / Seger formula):
 R₂O/RO (flux oxides): lower silica's melting point
   Na₂O, K₂O (from feldspar) — warm, fluid
   CaO (from whiting) — cool, hard surface
   MgO, BaO, ZnO — specialty effects

 Al₂O₃ (alumina): stiffens the melt; prevents flow; clarity
   Too little: glaze too fluid (runs off)
   Too much: underfired look; matte

 SiO₂ (silica): the glass network
   Most of the glaze by weight
   Sources: quartz, feldspar, clay itself
```

---

## Glaze Chemistry: The Seger / Unity Molecular Formula

```
UNITY MOLECULAR FORMULA (UMF)
==============================
The UMF is not standard stoichiometry — it's a normalization convention
specific to ceramics. Standard molar notation expresses each component as
absolute moles. UMF sets flux oxides (RO + R₂O) to sum = 1.00, then
expresses Al₂O₃ and SiO₂ relative to that unity. This lets you compare
glaze structure across recipes regardless of batch size, and makes the
flux balance (which combination of Na/K/Ca/Mg/etc.) directly readable.

Normalize ALL flux oxides to sum = 1.00
Then express alumina and silica relative to that unity

EXAMPLE: typical Cone 10 stoneware glaze
 RO/R₂O group (fluxes) = 1.00 total:
   0.30 K₂O  (potassium — warm, bright)
   0.30 CaO  (calcium — cool, hard)
   0.40 MgO  (magnesium — satin to matte)
            ──────
            1.00

 Al₂O₃: 0.30 mol  (stiffener — medium value)
 SiO₂:  3.50 mol  (glass network — medium-high)

RATIOS THAT MATTER:
 SiO₂ : Al₂O₃  =  3.50 : 0.30 ≈ 11.7  (typical: 8–13)
 Silica too low: matte, underfired appearance, possible crazing
 Silica too high: difficulty melting; may devitrify (crystallize)

 Al₂O₃ range: 0.25–0.50 typical for studio glazes
 High Al₂O₃ (0.40+): matte surfaces; "refractory matte"
 Low Al₂O₃ (0.15–): very glossy, fluid; crystalline potential

TOOLS:
 Insight (software): commercial glaze calculator; industry standard
 Glazy.org: open-source glaze database + UMF calculator
             10,000+ recipes shared; searchable by temperature/type
 Digitalfire (Tony Hansen): extensive reference; Insight integration
```

---

## Flux Oxides and Their Effects

```
FLUX              SOURCE                EFFECT AT MATURATION
=====             ======                ====================
K₂O + Na₂O       Feldspar, Cornwall    Warm, fluid, slightly glossy
(combined as      stone, soda ash       Primary flux in most traditional
"KNaO")           frits                 glazes; feldspar provides both
                                        + brings silica and alumina

CaO               Whiting (CaCO₃),      High-fire flux (above 1,100°C);
(calcium)         wollastonite          cool, bright, hard surface;
                                        promotes crystalline textures
                                        at high percentages; most common
                                        high-fire flux

MgO               Dolomite              High-fire only; matte at >0.3 mol;
(magnesium)       (CaMg(CO₃)₂),        "magnesia matte"; satiny surface;
                  talc                  smooth and pleasant; popular in
                                        studio ceramics

ZnO               Zinc oxide            Variable: small amounts promote
(zinc)                                  gloss; larger amounts → matte
                                        or crystalline; sensitive to
                                        atmosphere (can crawl in reduction)

BaO               Barium carbonate      Distinctive satin matte; good
(barium)                                color response; RAW = TOXIC
                                        (do not breathe dust; fired = stable)

Li₂O              Lithium carbonate,    Strong low-fire flux; extends
(lithium)         spodumene             color range; reduces thermal
                                        expansion

B₂O₃              Gerstley borate,      Strong flux at all temperatures;
(boron)           colemanite, borax,    common in low-fire; glossy;
                  frits                 helps bright colors develop

PbO               Lead oxide (historical) BANNED for food ware; was the
(lead)                                   universal low-fire flux pre-1970;
                                         brilliant, fluid, flexible
                                         Historical majolica depended on Pb
```

---

## Glaze Surface Types

A glaze can be transparent or opaque. Surface appearance and opacity are separate characteristics, so a glossy glaze need not be transparent [@wamCeramicsCare].

```
GLOSS
======
Smooth, reflective; light bounces off uniformly
High silica relative to alumina
Fully melted; surface tension smoothed
Kitchen-tile look; commercial standard for functional ware

MATTE
======
Non-reflective; several mechanisms:
 Alumina matte: excess Al₂O₃ raises melting point → incomplete melt
                Dry, sometimes rough; unpleasant texture
 Calcium matte: high CaO → micro-crystals form at surface during cooling
                Smooth and velvety; highly prized in studio ceramics
 Barium matte: similar to calcium; distinctive
 Zinc matte:   high ZnO; variable results by atmosphere
 Underfired:   partial melt = matte (also = pinholing, crawling risk)

SATIN / VELVET
==============
Between gloss and matte; most sought in studio aesthetics
Very smooth under touch; subtle low reflectivity
Achieved: balanced CaO+MgO; careful firing; mid-range silica

CRYSTALLINE
============
Macro-crystals (1–5 cm) grown within glaze during controlled cooling
```

### Crystalline Glazes

```
CRYSTALLINE GLAZE PROCESS
==========================

Chemistry: high ZnO (25–35%); no alumina (alumina prevents crystal growth);
           high silica; very fluid

Firing schedule (critical):
 1. Rise to peak temperature (~1,285°C)
 2. Crash cool rapidly to crystallization temperature (1,050–1,100°C)
    → zinc silicate (willemite, ZnSiO₄) nucleates
 3. Hold at crystal growth temperature for 2–4 hours
    → crystals grow; longer hold = larger crystals
 4. Cool normally to completion

Requirements:
 Catch plate: glaze is extremely fluid; piece must stand over a
              catch plate (glazed separately) to collect runoff
 Perfect temperature control: electric kiln with digital controller
 Each piece unique: crystal placement random and unpredictable

Japanese tradition: yukizome (snowflake glaze); also German studio ceramics
Contemporary masters: Kelley Breslin, Karl Borgeson, others
```

---

## Colorant Oxides in Detail

```
IRON (Fe₂O₃ / FeO) — The most versatile
==========================================
%     Oxidation         Reduction        Notes
===   =========         =========        =====
1-2%  Light amber/tan   Celadon green    Classic celadon: 1-3% iron,
                                          reduction, Cone 10
3-5%  Amber/honey       Blue-green       Tenmoku starts developing
5-8%  Rich tan/brown    Gray-green       Partial tenmoku
8-12% Dark brown/black  Tenmoku (black)  Classic Song Dynasty tenmoku
15%+  Saturated glaze   Metallic black   "Persimmon" in reduction;
                         (iron red)       oil-spot (bubbles burst)

TENMOKU: Jian ware (Song dynasty) — black glaze with oil-spot
         hare's fur, rust spot variations; tea bowl aesthetic

COBALT (CoO) — Most powerful
============================
0.25-0.5%: Strong, clean blue
0.5-1%:    Vivid to deep blue
1-2%:      Deep to very deep blue
2-5%:      Nearly black
Not atmosphere-sensitive (stays blue in oxidation and reduction)
Historical: Yuan/Ming blue-and-white = cobalt imported from Persia

COPPER (CuO) — Most atmosphere-sensitive
=========================================
Oxidation:    1-3%: turquoise; 3-5%: green; +CaO → bright
Reduction:    0.5-2%: copper red (sang de boeuf) — spectacular
              "Flambe": red + purple/blue streaks
              "Peach bloom": pale pink + green areas
Requirement:  precise reduction — too much → metallic gray; too little → green
History:      Song Dynasty Jun ware blue-purple; flambe from copper

MANGANESE (MnO₂)
=================
2-5%: purple-brown
5-10%: warm black
+ Cobalt: deep rich black
+ Cobalt + iron: warm black with surface texture
In clay body: Manganese dioxide in stoneware clay = "manganese speckling"

CHROME (Cr₂O₃)
===============
1-3% alone: stable green (all atmospheres, all temperatures)
+ Tin: pink / salmon / coral (chrome-tin reaction)
+ Lead (historical): brilliant red-orange (now restricted; toxic)
Do NOT use chrome + tin in same kiln load: chrome vapors contaminate
tin-glazed ware → pink/gray contamination on supposedly white pieces

TITANIUM (TiO₂)
===============
2-5% alone: creamy white opacifier; slight warmth
+ Iron (rutile): promotes crystal growth; warm tans/oranges/golds;
                  "rutile" texture (swirling, breaking color)
                  Rutile (TiO₂ + FeO mix) = same effect from natural mineral

TIN (SnO₂) — THE OPACIFIER
============================
8-12%: fully opaque white
Traditional opacifier for white background (majolica/delftware)
Expensive: replaced in modern industrial by zircon (cheaper)
Tin gives different quality of white: warmer, livelier than zirconia
```

---

## Glaze Problems and Causes

```
DEFECT          CAUSE                    SOLUTION
=======         =====                    ========
CRAWLING        High shrinkage glaze;    Reduce CMC/glaze thickness;
(glaze pulls    dust/oil on surface;     clean bisqueware; reformulate
back, bare      overfired bisque         lower-shrinkage recipe
spots)

CRAZING         Glaze expands/contracts  Increase silica/alumina in glaze;
(fine cracks    more than body           match thermal expansion coefficients;
in glaze        (glaze in tension)       fire slower cool

SHIVERING       Glaze contracts LESS     Decrease silica in glaze;
(glaze pops     than body                increase flux
off in chips)   (glaze in compression)

PINHOLING       Gases escaping during    Slow ramp to peak; soak longer;
(small holes    glaze melt; too-fast     smooth bisque surface
in surface)     firing

BLISTERING      Gases trapped;           Slow firing; ensure organics
(larger         overfired               burned out before reduction
bubbles)

RUNNING         Too fluid; too much      Reduce flux; increase Al₂O₃;
(dripping)      flux for temperature     lower firing temperature
```

---

## Glaze Application

```
APPLICATION METHODS
====================

DIPPING (best):
 Bisqueware submerged in bucket of glaze slip
 Even coat throughout; fast; professional
 Requirement: uniform glaze specific gravity (1.40–1.50 g/cm³ typical)
 Thickness: 1–2mm wet coat; ~0.5–0.8mm fired

POURING:
 Pour over and into piece
 Used for large pieces; complex forms
 Combination: pour interior; dip exterior

BRUSHING:
 Single-stroke brushwork; deliberate texture
 Japanese tradition (hakeme = brush marks as decoration)
 Risk: brush marks visible; multiple coats for coverage

SPRAYING:
 Compressed air gun + spray booth
 Even thin coat on large/complex forms
 Silica dust hazard: essential ventilation + respirator
 Industrial standard for large production

WAX RESIST:
 Hot wax (beeswax) or commercial cold wax resist
 Brush on surfaces where glaze should NOT adhere
 → design lines, bands, masked areas; wax burns off in firing

THICKNESS CONTROL:
 Too thick: crawling (glaze shrinks, pulls back, bare spots)
 Too thin: dry looking, pinholing, pale color
 Test: scratch test with fingernail; 1mm wet impression = correct
 Specific gravity: hydrometer measurement of glaze suspension density
```

---

## Common Confusion Points

**Lead-glazed maiolica isn't toxic when fired**:
Raw lead oxide in a glaze is toxic (handle with full precautions). Fired lead glaze is stable at normal cooking temperatures. However, acid foods (vinegar, citrus) can leach lead from underfired or craized lead glazes — hence the modern food-safety regulations that effectively eliminated lead-glazed production.

**"Food-safe glaze" ≠ archival glaze**:
A food-safe fired glaze doesn't leach metals at detectable levels from normal use. Whether a studio-mixed glaze is food-safe requires testing — you can't determine it visually. Commercial food-safe certified glazes are tested; self-formulated glazes may not be.

**Glaze color in the bucket ≠ fired color**:
Most unfired glaze materials are gray, brown, or white. The color only develops in firing. Cobalt carbonate (blue) fires blue; iron (red-brown powder) fires tan-to-black depending on atmosphere. This is the most common surprise for beginners.

**Crazing is not always a defect**:
In Guan ware (Song Dynasty), crazing is a deliberate and celebrated aesthetic. In a functional cup intended for hot liquids, crazing risks leaking and harboring bacteria.

---

## Cross-References

- `ceramics/03-DRYING-FIRING.md` — kiln schedule and glaze maturity.
- `glassmaking/01-GLASS-SCIENCE.md` — glass chemistry behind glaze melts.
- `pigments/01-PREHISTORIC-EARTH.md` — oxide colorants and mineral pigment chemistry.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Whether white opaque earthenware must be food-safe | Lead-free tin glaze with 8-12 percent SnO2 | Opacity is not the same as leach safety; test fired ware. |
| Whether blue-on-white should survive firing | Cobalt underglaze plus clear glaze | Cobalt is powerful and can bleed; application thickness matters. |
| Whether celadon green is the target | 1-2 percent iron in high-fire reduction | Body color, glaze thickness, and atmosphere timing shift the result. |
| Whether copper red is feasible | 0.5-1.5 percent copper in Cone 10 gas reduction | Small atmosphere differences can turn red to green, clear, or muddy. |
| Whether a matte satin surface is desired | CaO/MgO flux balance with medium Al2O3 | Matte glazes can be underfired, rough, or harder to clean if poorly formulated. |
| Whether crystalline surfaces are the goal | High ZnO, low/no Al2O3, controlled cooling | Crystals need schedule precision and may run dramatically. |
| Whether visual breaking/unpredictability is wanted | Rutile with TiO2 and iron | Rutile effects are body, thickness, and atmosphere sensitive. |
| Whether classical tenmoku is the goal | 8-12 percent iron in Cone 10-12 reduction | Iron saturation produces beauty only within a narrow melt/atmosphere window. |
| Whether orange-peel texture must avoid salt kiln | Crystalline or crawl-glaze approach | Texture without vapor glazing may sacrifice durability or cleanability. |
| Whether bright commercial color is the priority | Low-fire commercial stains around Cone 06 | Bright palette usually trades against high-fire durability and surface depth. |
