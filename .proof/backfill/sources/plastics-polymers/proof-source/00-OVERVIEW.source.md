---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/plastics-polymers/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/plastics-polymers/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:plastics-polymers:overview
kind: guide
module: plastics-polymers
section: plastics-polymers
title: Plastics and Polymers - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: plastics-polymers/00-OVERVIEW.md
canonical_path: plastics-polymers/00-OVERVIEW.md
backsource_ids: [proof-backfill:plastics-polymers:00-overview, git-history:plastics-polymers:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Plastics & Polymers — Landscape and Taxonomy

## The Big Picture

```
+------------------------------------------------------------------+
|                    THE POLYMER UNIVERSE                          |
|                                                                  |
|   NATURAL POLYMERS              SYNTHETIC POLYMERS               |
|   ---------------               -----------------                |
|   Cellulose, Starch             +-------------+                  |
|   Silk, Wool, Lignin            |             |                  |
|   Natural Rubber (NR)       THERMO-       THERMO-    ELASTO-     |
|   DNA, Proteins              PLASTICS       SETS       MERS      |
|                                  |             |          |      |
|                              Melt &       Cross-    Stretch &    |
|                              reprocess    linked    recover      |
|                                  |             |          |      |
|                          PE,PP,PET      Epoxy,PU   NR,SBR,       |
|                          PS,PVC,ABS     Phenolic   EPDM,         |
|                          Nylon,PC       Melamine   Silicone      |
+------------------------------------------------------------------+
```

Polymer = Greek *polymeros*: "many parts." A macromolecule built by linking
small repeat units (monomers) via covalent bonds. Everything from grocery bags
to jet engine housings to DNA is some version of this architecture.

---

## The Three-Way Split

A thermosetting polymer cures irreversibly into an infusible, insoluble polymer network [@plast-iupac-thermosetting].

```
+---------------------+---------------------+---------------------+
|   THERMOPLASTICS    |     THERMOSETS      |     ELASTOMERS      |
+---------------------+---------------------+---------------------+
| Linear / branched   | Cross-linked 3D     | Lightly cross-      |
| chains — no bonds   | network — permanent | linked or strongly  |
| between chains      | covalent bonds      | entangled chains    |
+---------------------+---------------------+---------------------+
| Melt on heating     | Cannot melt —       | Large reversible    |
| Resolidify on cool  | char/decompose      | deformation (~500%) |
+---------------------+---------------------+---------------------+
| Recyclable by melt  | NOT recyclable by   | Partially recyclable|
| process (in theory) | melt process        | (ground rubber)     |
+---------------------+---------------------+---------------------+
| ~80% of global      | ~15% of global      | ~5% + rubber sector |
| plastic production  | plastic production  | (tires, seals)      |
+---------------------+---------------------+---------------------+
| PE, PP, PVC, PET,   | Epoxy, polyester,   | NR, SBR, EPDM,     |
| PS, ABS, Nylon, PC  | phenolic, PU rigid  | NBR, silicone, CR   |
+---------------------+---------------------+---------------------+
```

---

## Commodity → Engineering → High-Performance Ladder

```
PERFORMANCE / COST

HIGH  |                                          [PEEK, PPS, PI]
      |                                     [Polyimide, PTFE]
      |                        [POM, Nylon, PC, PMMA, PBT]
      |             [ABS, PET-eng, HDPE, PET-bottle, PBT]
LOW   |   [LDPE film, LLDPE, PP, PVC, GPPS, EPS, PET bottle]
      +-------------------------------------------------------> VOLUME
              HIGH (billions kg/yr)          LOW (thousands kg/yr)
```

| Tier | Examples | Typical Use | USD/kg approx |
|------|----------|-------------|---------------|
| **Commodity** | PE, PP, PVC, PS, PET | Packaging, pipe, film | $1–2 |
| **Engineering** | ABS, PC, Nylon, POM, PMMA | Auto, electronics, gears | $3–8 |
| **High-performance** | PEEK, PPS, PI, PTFE, LCP | Aerospace, medical, chemical | $50–200+ |

---

## Five Numbers That Govern Behavior

```
+--------------------------------------------------------------+
|  CRITICAL PARAMETERS FOR ANY POLYMER                         |
|                                                              |
|  Tg  — Glass Transition Temperature                          |
|         Below Tg: glassy / brittle / stiff                   |
|         Above Tg: rubbery / leathery / ductile               |
|         PET: 80°C   PC: 147°C   PMMA: 105°C                  |
|                                                              |
|  Tm  — Melt Temperature (crystalline polymers only)          |
|         Amorphous polymers have no sharp Tm                  |
|         PP: 160–170°C   HDPE: 130–135°C   PET: 260°C         |
|                                                              |
|  Mw  — Weight-average Molecular Weight                       |
|  Mn  — Number-average Molecular Weight                       |
|         HDPE: Mw ~ 100,000–500,000 g/mol                     |
|         Ultra-high: UHMWPE ~ 3,000,000–6,000,000 g/mol       |
|                                                              |
|  PDI — Polydispersity Index = Mw/Mn                          |
|         PDI ~ 1.0: perfectly monodisperse (theoretical)      |
|         PDI ~ 1.1: living polymerization (anionic, ATRP)     |
|         PDI ~ 2.0: free radical (most commodity plastics)    |
|         PDI > 5: controlled degradation or branching         |
+--------------------------------------------------------------+
```

---

## The Major Polymer Families

```
POLYOLEFINS  (C-C backbone, no heteroatoms)
  PE   — polyethylene       LDPE / LLDPE / HDPE / UHMWPE
  PP   — polypropylene      Isotactic / syndiotactic / atactic
  PB-1 — polybutene-1       Pipe, packaging

STYRENICS  (benzene ring pendant)
  PS   — polystyrene        GPPS (general purpose) / HIPS / EPS (foam)
  ABS  — acrylonitrile-butadiene-styrene   (rubber-toughened)
  SAN  — styrene-acrylonitrile

VINYLS  (halogen or polar groups)
  PVC  — polyvinyl chloride         Rigid / Flexible (plasticized)
  PVDC — polyvinylidene chloride    Barrier film (Saran)
  PVDF — polyvinylidene fluoride    Chemical resistance, piezo
  PTFE — polytetrafluoroethylene    Teflon — extreme chem/temp resistance

POLYESTERS
  PET  — polyethylene terephthalate  Bottle, fiber, film
  PBT  — polybutylene terephthalate  Engineering connector, auto
  PC   — polycarbonate (bisphenol-A) Optical, impact, medical

POLYAMIDES (Nylons)
  PA-6    Caprolactam ring opening     Fiber, film
  PA-66   Adipic acid + hexamethylene  Fiber, engineering
  PA-12   Long-chain, low moisture     Fuel tubing, flexible
  Aramids — Kevlar (PPTA), Nomex (PMIA) — fiber only, high-strength

POLYURETHANES
  Flexible foam  (cushions, mattresses)
  Rigid foam     (insulation boards)
  Elastomer      (shoe soles, wheels)
  Coating/adhesive  (two-part systems)

THERMOSETS
  Epoxy          Structural adhesive, PCB substrate, aerospace matrix
  Phenolic       Bakelite — first synthetic plastic (1907)
  Unsaturated PE Fiberglass boats, consumer parts
  Melamine-F     Laminates, dinnerware
  Cyanate ester  High-Tg aerospace (>250°C)

ELASTOMERS
  NR   — natural rubber (cis-1,4-polyisoprene)
  SBR  — styrene-butadiene rubber  (tire tread)
  EPDM — ethylene propylene diene  (roofing, auto weather seal)
  NBR  — nitrile rubber            (oil resistance, gloves)
  CR   — neoprene                  (wetsuits, hose)
  VMQ  — silicone                  (high-temp, medical)
```

---

## Global Production Context

~400 million metric tons/year (2023 estimate):

| Family | % of total |
|--------|-----------|
| Polyolefins (PE + PP) | ~45% |
| PVC | ~12% |
| PET | ~8% |
| PS + ABS | ~7% |
| PU | ~6% |
| Other (Nylon, PC, thermosets, elastomers) | ~22% |

End use sectors: Packaging ~40%, Construction ~20%, Automotive ~10%,
Electrical/Electronics ~6%, Agriculture ~5%, Other ~19%.

---

## Directory Contents

| File | Topic |
|------|-------|
| 01-POLYMER-CHEMISTRY.md | Chain architecture, Mw/Mn, PDI, Tg, crystallinity |
| 02-THERMOPLASTICS.md | PE, PP, PET, PS, PVC — structures and grades |
| 03-THERMOSETS.md | Epoxies, polyurethanes, phenolics — curing chemistry |
| 04-ELASTOMERS.md | Natural and synthetic rubber, vulcanization, TPEs |
| 05-PROCESSING.md | Injection molding, extrusion, blow molding, thermoforming |
| 06-ADDITIVES.md | Stabilizers, plasticizers, fillers, flame retardants |
| 07-ENVIRONMENTAL.md | Microplastics, degradation pathways, ocean accumulation |
| 08-BIOPLASTICS.md | PLA, PHA, starch blends — reality check vs. hype |
| 09-ADVANCED-POLYMERS.md | PEEK, PTFE, polyimide, LCP, self-healing polymers |

---

## Decision Cheat Sheet — Which Polymer Family?

| Need | Look here first |
|------|-----------------|
| Cheap film / packaging | PE (LDPE/LLDPE), PP, PET |
| Rigid transparent | PC, PMMA, PET, SAN |
| Impact-resistant opaque | ABS, HIPS, PP-impact |
| Chemical resistance (acids, bases, solvents) | HDPE, PTFE, PVDF, PP |
| High temperature service (>150°C) | PEEK, PPS, Polyimide, PFA |
| Electrical insulation + heat | PEEK, LCP, PPS |
| Flexible / elastomeric / seal | TPU, EPDM, silicone |
| Structural adhesive | Epoxy thermoset |
| Rigid foam insulation | Polyurethane rigid, EPS |
| Textile / rope / tire cord | Nylon, PET, Kevlar, NR/SBR |
| Biocompostable (certified) | PLA, PHA (with caveats) |

---

## Common Confusion Points

**"Plastic" vs. "Polymer"**: All plastics are polymers; not all polymers are
plastics. DNA, cellulose, and silk are biopolymers. "Plastic" implies synthetic
origin and ability to be molded — a subset of the polymer world.

**Thermoset harder than thermoplastic?** Not necessarily. UHMWPE and PEEK are
harder/stronger than many soft thermosets. The thermoset/thermoplastic split is
about cross-link architecture, not hardness ranking.

**PET bottle vs. PET fiber vs. PET film**: Same repeat unit
(–OC-C6H4-CO-O-CH2CH2–), radically different properties from orientation and
crystallinity control during processing.

**Resin identification codes (1–7)**: These identify the polymer type, not
curbside recyclability. #1 (PET) and #2 (HDPE) have actual infrastructure. #3
PVC, #6 PS, and #7 "other" are rarely accepted in practice.

**Vulcanization ≠ cross-linking in general**: Vulcanization specifically means
sulfur cross-linking of rubber. Thermosets also cross-link but via different
chemistry (epoxide ring-opening, condensation, etc.).
