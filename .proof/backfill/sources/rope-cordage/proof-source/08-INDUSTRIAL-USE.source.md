---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 08-INDUSTRIAL-USE.md or promote .proof/backfill/sources/rope-cordage/proof-source/08-INDUSTRIAL-USE.source.md after review"
proof_original: "08-INDUSTRIAL-USE.md"
proof_repair_command: "proof backfill 08-INDUSTRIAL-USE.md --output-source .proof/backfill/sources/rope-cordage/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:rope-cordage:industrial-use
kind: guide
module: rope-cordage
section: rope-cordage
title: Industrial Rope Use: Crane Slings, Arborist, Rescue, Mining
status: source-custody
source_custody: partial
current_path: rope-cordage/08-INDUSTRIAL-USE.md
canonical_path: rope-cordage/08-INDUSTRIAL-USE.md
backsource_ids: [proof-backfill:rope-cordage:08-industrial-use, git-history:rope-cordage:08-industrial-use]
concepts: [industrial, use]
root_concepts: [industrial, use]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Industrial Rope Use: Crane Slings, Arborist, Rescue, Mining

## The Industrial Landscape

OSHA requires covered fiber-rope slings to carry legible markings showing rated capacity for the hitch and angle, fiber type, and number of legs when applicable [@rope-cordage-source-08].

Industrial rope use spans lifting, tree work, rescue, and mining. Each has a governing standard and specific capacity requirements. The unifying principle: conservative safety factors because the consequences of failure (dropped loads, fallen workers) are irreversible.

```
INDUSTRIAL ROPE APPLICATIONS
==============================

  ┌──────────────────────────────────────────────────────────────────┐
  │  LIFTING/RIGGING          ARBORIST               RESCUE          │
  │  ASME B30.9               ANSI Z133              NFPA 1983       │
  │  ┌──────────────┐         ┌──────────────┐       ┌──────────────┐│
  │  │ Crane slings │         │ Climbing line│       │ Life safety  ││
  │  │ Roundslings  │         │ Throw line   │       │ rescue rope  ││
  │  │ Chain slings │         │ Lowering/    │       │ Belay rope   ││
  │  │ Wire rope    │         │ rigging line │       │ Pick-off rope││
  │  └──────────────┘         └──────────────┘       └──────────────┘│
  │   5:1–8:1 SF              10:1 SF                10:1 SF        │
  │                                                                   │
  │  MINING                                                          │
  │  ASME A17.1 (hoists), Mine Safety and Health Admin (MSHA)       │
  │  ┌──────────────┐                                               │
  │  │ Cage hoisting│                                               │
  │  │ Wire rope    │                                               │
  │  └──────────────┘                                               │
  │   Min 8:1 SF (persons)                                          │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Synthetic Slings

Slings attach loads to crane hooks. Three sling types with distinct properties and capacity tables.

```
SLING TYPE COMPARISON (ASME B30.9, ASME B30.10)
=================================================

  WEB SLING (flat polyester webbing):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Construction: Flat woven polyester strap, sewn loop eyes        │
  │  Width: 1"–6"; thickness: 1–6 layers                             │
  │  Rated capacity: single leg, vertical (WLL)                      │
  │  ┌──────────────────────────────────────────────────────────┐    │
  │  │  Width   Single Leg WLL    Choker WLL  Basket WLL        │   │
  │  │  1"        1,600 lb       1,200 lb     3,200 lb          │   │
  │  │  2"        3,100 lb       2,300 lb     6,200 lb          │   │
  │  │  3"        6,200 lb       4,700 lb    12,400 lb          │   │
  │  │  4"        8,400 lb       6,300 lb    16,800 lb          │   │
  │  │  6"       14,100 lb      10,600 lb    28,200 lb          │   │
  │  └──────────────────────────────────────────────────────────┘   │
  │  Advantage: Gentle on polished or delicate load surfaces       │
  │  Limitation: Cuts easily; inspect before every use             │
  └──────────────────────────────────────────────────────────────────┘

  ROUND SLING (polyester fiber bundle in protective tubular sheath):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Construction: Parallel polyester yarns in continuous loop,      │
  │    inside protective tubular cover                               │
  │  Capacity by color code (ASME B30.9):                            │
  │  ┌──────────────────────────────────────────────────────────┐    │
  │  │  Color    Vertical WLL   Choker WLL    Basket WLL        │   │
  │  │  Purple      2,100 lb     1,680 lb      4,200 lb        │   │
  │  │  Green       4,200 lb     3,360 lb      8,400 lb        │   │
  │  │  Yellow      8,400 lb     6,720 lb     16,800 lb        │   │
  │  │  Tan        16,800 lb    13,440 lb     33,600 lb        │   │
  │  │  Red        25,000 lb    20,000 lb     50,000 lb        │   │
  │  │  White      31,000 lb    24,800 lb     62,000 lb        │   │
  │  │  Blue       40,000 lb    32,000 lb     80,000 lb        │   │
  │  │  Orange     90,000 lb    72,000 lb    180,000 lb        │   │
  │  └──────────────────────────────────────────────────────────┘   │
  │  Advantage: Flexible, conforming, gentle; no snagging parts    │
  │  Inspection: Check cover; if torn, inspect core for cuts       │
  └──────────────────────────────────────────────────────────────────┘

  CHAIN SLING:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Construction: Alloy steel Grade 80 or Grade 100 chains          │
  │  Advantage: Heat-resistant; abrasion-resistant; dimensional      │
  │    stability; can be repaired in field (link replacement)        │
  │  Use: Hot loads (>250°F), sharp edges, rough surfaces            │
  │  Capacity: Grade 80, 5/16" = 4,500 lb single leg WLL             │
  │    Grade 80, 1/2" = 11,250 lb; 3/4" = 28,300 lb single leg       │
  │  Inspection: Stretching of links (>3%), cracks, nicks, corr.     │
  └──────────────────────────────────────────────────────────────────┘
```

### Sling Configuration Capacity Factors

| Configuration | Capacity Factor | Notes |
|---------------|----------------|-------|
| Vertical (single leg) | 1.0 × WLL | Baseline |
| Choker | 0.75 × WLL | Reduced — choke radius reduces capacity |
| Basket (two legs, 90°) | 2.0 × WLL | Both legs load |
| Two-leg bridle, 60° included angle | 1.73 × WLL | cos(30°) factor |
| Two-leg bridle, 90° included angle | 1.41 × WLL | Angle penalty |
| Two-leg bridle, 120° included angle | 1.0 × WLL | Same as single |
| Spreader bar (parallel legs) | 2.0 × WLL | Spreader eliminates angle |

**Angle rule**: As included angle increases above 60°, horizontal component grows. Never exceed 120° included angle (sling becomes destructive to itself and load).

---

## Arborist Lines

Tree work involves unique rope requirements: ropes must handle chainsaw proximity, tree bark abrasion, and support a climber at dynamic loads (movement + fall potential).

```
ARBORIST ROPE STANDARDS
========================

  GOVERNING STANDARD: ANSI Z133 (Safety Requirements for Arboricultural
  Operations) and ANSI/ASCA A300 standards

  ARBORIST CLIMBING LINE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Type:    Low-elongation kernmantle (static type) OR             │
  │           Modified dynamic (some elongation for movement)        │
  │  Diameter: 11–12.7 mm (7/16"–1/2") most common                   │
  │  Material: Polyester or nylon kernmantle                         │
  │  MBS:     Minimum 7,200 lb (32 kN) per ANSI Z133                 │
  │  WLL:     720 lb minimum (10:1 SF applied)                       │
  │                                                                  │
  │  KEY DIFFERENCE FROM CLIMBING ROPE:                              │
  │  Rock climbing rope: High elongation → absorbs fall force        │
  │  Arborist rope: Low elongation → stable positioning in tree      │
  │  Both must handle shock loads (dynamic factor from jumps,        │
  │  swings, bounce loading while working)                           │
  └──────────────────────────────────────────────────────────────────┘

  RIGGING LINE (for lowering cut sections):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Purpose: Controlled lowering of cut wood sections               │
  │  Type:    Very low elongation, high MBS (heavy sections)         │
  │  Diameter: 5/8"–3/4" polyester double braid                      │
  │  MBS:     Minimum 9,000–25,000 lb depending on tree section      │
  │  Friction device: Port-a-wrap or block/tackle system             │
  │                                                                  │
  │  DYNAMIC LOADING IN RIGGING:                                     │
  │  A falling section accelerates before rope goes taut             │
  │  Dynamic factor: up to 2–4× static weight at arrest              │
  │  EXAMPLE: 200 lb section falls 2 ft before taut →                │
  │    Peak force estimate: 800–1,600 lb dynamic                     │
  │    Rigging system must handle this safely                        │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Technical Rescue: NFPA 1983

NFPA 1983 governs rope and hardware used in life-safety rescue operations by fire departments and technical rescue teams.

```
NFPA 1983 ROPE CATEGORIES
==========================

  GENERAL USE (2-person load):
  ┌──────────────────────────────────────────────────────────────────┐
  │  MBS: ≥ 8,992 lb (40 kN) — supports 2 persons                    │
  │  Application: High-angle rescue, confined space, structural      │
  │  SF: 10:1 on single-person loads (4 kN)                          │
  └──────────────────────────────────────────────────────────────────┘

  TECHNICAL USE (1-person load):
  ┌──────────────────────────────────────────────────────────────────┐
  │  MBS: ≥ 4,496 lb (20 kN) — single person with gear               │
  │  Application: Most rope rescue operations, single-line lowering  │
  └──────────────────────────────────────────────────────────────────┘

  ESCAPE ROPE (single-use self-rescue):
  ┌──────────────────────────────────────────────────────────────────┐
  │  MBS: ≥ 2,922 lb (13 kN) — minimum single-use, single person     │
  │  Application: Firefighter self-rescue from window/building       │
  │  SINGLE USE ONLY — discard after any life-safety event           │
  │  NOT for: rescue of others, multi-person loads                   │
  └──────────────────────────────────────────────────────────────────┘

  RESCUE SYSTEM CONFIGURATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Typical 2-line high-angle system:                               │
  │  LINE 1 (main): Load and attendant (2 persons)                   │
  │  LINE 2 (belay): Independent backup; must also hold load         │
  │  Both lines: NFPA 1983 General Use rated                         │
  │  Attendant: Controls descent rate on main line                   │
  │  Belay: Minimum one backup person on independent belay line      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Mining Hoist Wire Rope

Mining hoists present the most demanding wire rope application: continuous duty, multi-layer drum winding, very long length under tension.

```
MINING HOIST WIRE ROPE
=======================

  GOVERNING STANDARD: ASME A17.1 (elevators), MSHA 30 CFR Part 57/56

  ROPE CONSTRUCTION FOR HOISTING:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ROPE TYPE: 6×36 classification (6 strands × 36 wires approx.)   │
  │  Flexibility required: Multi-layer drum winding                  │
  │                                                                  │
  │  TORQUE-BALANCED CONSTRUCTION:                                   │
  │  Single-drum hoists: rope must not rotate under load             │
  │  Solution: Rotation-resistant rope (multi-layer counter-twisted) │
  │  ┌──────────────────────────────────────────────────────────┐    │
  │  │  Inner layer:  right-lay strands                        │   │
  │  │  Outer layer:  left-lay strands                         │   │
  │  │  Under load: both layers want to untwist → cancel out   │   │
  │  └──────────────────────────────────────────────────────────┘   │
  │                                                                   │
  │  MULTI-LAYER DRUM WINDING:                                     │
  │  Long mine shafts require many rope layers on drum             │
  │  Lower layers crushed by upper layers → rope must tolerate     │
  │  radial crushing without strand distortion                     │
  │  Solution: IWRC (Independent Wire Rope Core) instead of        │
  │    fiber core — stiffer, resists crushing                      │
  └──────────────────────────────────────────────────────────────────┘

  WIRE ROPE DISCARD CRITERIA (ASME B30.2 for mining hoists):
  ┌──────────────────────────────────────────────────────────────────┐
  │  BROKEN WIRE CRITERIA:                                           │
  │  • 6 broken wires in one lay length of rope                      │
  │  • 3 broken wires in one strand, one lay length                  │
  │  • Any broken wires in valley (between strands) position         │
  │                                                                  │
  │  DIAMETER REDUCTION:                                             │
  │  • > 10% reduction from nominal diameter                         │
  │  (Diameter reduction = internal corrosion or core failure)       │
  │                                                                  │
  │  OTHER:                                                          │
  │  • Kink, sharp bend, bird-cage, core protrusion                  │
  │  • Corrosion (pitting on wires)                                  │
  │  • Heat damage (discoloration, loss of wire ductility)           │
  │  • Any abnormal deformation                                      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Industrial Inspection Checklists

```
PRE-USE ROPE INSPECTION (ASME B30.9 / NFPA 1983):
===================================================

  VISUAL INSPECTION (before each use):
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Run rope through hands, entire length                         │
  │  ② Hard spots or lumps → internal damage; remove from service    │
  │  ③ Soft spots or flat sections → core damage; remove from svc    │
  │  ④ Glazing or polished areas → friction damage; evaluate         │
  │  ⑤ Cuts, abrasion through sheath → check core; if damaged,       │
  │     remove from service                                          │
  │  ⑥ Kinks → discard (permanent geometry change)                   │
  │  ⑦ Discoloration → chemical damage; test before reuse            │
  │  ⑧ Stiffness → chemical or UV degradation; test or discard       │
  └──────────────────────────────────────────────────────────────────┘

  PERIODIC INSPECTION (annual minimum, ASME):
  ┌──────────────────────────────────────────────────────────────────┐
  │  By qualified person; document and tag with last inspection      │
  │  date and inspector's name                                       │
  │  Evaluate: elongation history, number of uses, load history      │
  │  Life-safety rope: consider replacement at 10 years or after     │
  │  any significant event regardless of condition                   │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Decision Cheat Sheet

| Industrial Situation | Rope/Sling Choice |
|----------------------|------------------|
| Crane lift, general loads | Polyester round sling, color-coded WLL |
| Crane lift, hot metal/furnace | Alloy chain sling (Grade 80 minimum) |
| Crane lift, fragile/polished surface | Web sling (wide load distribution, soft) |
| Arborist climbing line | 12.7mm polyester kernmantle, ANSI Z133 |
| Arborist rigging (lowering) | 5/8"–3/4" polyester double braid |
| Technical rescue, 2-person | NFPA 1983 General Use, ≥40 kN MBS |
| Self-rescue, single use | NFPA 1983 Escape, ≥13 kN MBS |
| Mine cage hoist | 6×36 rotation-resistant wire rope, IWRC |

---

## Common Confusion Points

**WLL color codes for round slings are standardized.** Do not confuse color codes between sling types. Web sling color codes are size/capacity indicators per manufacturer, not universal. Round sling color codes (ASME B30.9) are universal across manufacturers — purple = 2,100 lb, orange = 90,000 lb.

**Angle matters as much as WLL.** A 10,000 lb WLL round sling used in a two-leg bridle with 120° included angle has an effective capacity of only 10,000 lb (same as single leg — the geometry cancels the second leg benefit). Horizontal components at high angles can exceed the sling WLL even though the vertical load is within limits.

**Life safety rope is single-purpose.** NFPA 1983 rescue rope must not be used for training (dedicate separate training ropes), abseiling at outdoor sites, or any purpose other than documented life-safety rescue operations. After any life-safety event, remove from service — the rope may have been loaded to a significant fraction of MBS.

**Wire rope condition is measured in broken wires, not appearance.** A slightly rusty wire rope that has 2 broken wires per lay is safer than a shiny wire rope with 8 broken wires per lay. Count broken wires; external appearance is not the primary inspection criterion.
