---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 09-MODERN-SYNTHETICS.md or promote .proof/backfill/sources/rope-cordage/proof-source/09-MODERN-SYNTHETICS.source.md after review"
proof_original: "09-MODERN-SYNTHETICS.md"
proof_repair_command: "proof backfill 09-MODERN-SYNTHETICS.md --output-source .proof/backfill/sources/rope-cordage/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:rope-cordage:modern-synthetics
kind: guide
module: rope-cordage
section: rope-cordage
title: Modern Synthetic Rope: UHMWPE, Aramid, Vectran, PBO
status: source-custody
source_custody: partial
current_path: rope-cordage/09-MODERN-SYNTHETICS.md
canonical_path: rope-cordage/09-MODERN-SYNTHETICS.md
backsource_ids: [proof-backfill:rope-cordage:09-modern-synthetics, git-history:rope-cordage:09-modern-synthetics]
concepts: [modern, synthetics]
root_concepts: [modern, synthetics]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Modern Synthetic Rope: UHMWPE, Aramid, Vectran, PBO

## The High-Performance Landscape

High-modulus polyethylene fibers have much lower elastic elongation than nylon fibers [@rope-cordage-source-09].

High-performance synthetic fibers represent a 10–100× improvement over natural fibers and 5–15× over commodity synthetics. The performance comes from polymer chain orientation: in UHMWPE, crystalline regions of highly oriented molecular chains approach theoretical tensile efficiency. The tradeoffs are UV degradation, thermal sensitivity, or bending fatigue — a different limitation for each fiber family.

```
HIGH-PERFORMANCE FIBER COMPARISON
===================================

  ┌─────────────────────────────────────────────────────────────────────┐
  │                  NORMALIZED PERFORMANCE (polyester = 1.0)           │
  │                                                                     │
  │  Property          Polyester  Nylon  UHMWPE  Aramid  Vectran  PBO   │
  │  ────────────────────────────────────────────────────────────────── │
  │  Tensile strength  1.0        0.9    3.0–3.5 3.0–3.5 2.8–3.1 5.5    │
  │  Strength/weight   1.0        1.3    4.0–4.5 3.2–3.5 2.9–3.2 5.3    │
  │  Elongation (rope) 1.0        2.0    0.3     0.3     0.3     0.3    │
  │  Creep             1.0        1.5    0.6     0.5     0.1     0.3    │
  │  UV stability      1.0        0.8    0.5     0.1     0.5     0.05   │
  │  Heat stability    1.0        0.8    0.2     3.0     1.0     1.5    │
  │  Bending fatigue   1.0        1.2    0.8     0.2     0.6     0.4    │
  │  Cost (relative)   1.0        0.8    8–15    7–12    12–20   25–40  │
  └─────────────────────────────────────────────────────────────────────┘

  VALUES RELATIVE: Polyester = 1.0 in each row.
  Higher = better for all except elongation/creep (lower = better for
  applications needing low stretch).
```

---

## UHMWPE — Ultra-High Molecular Weight Polyethylene

### Product Names: Dyneema (DSM/Avient), Spectra (Honeywell)

```
UHMWPE FIBER SCIENCE
======================

  WHAT MAKES IT DIFFERENT FROM NORMAL POLYETHYLENE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Normal HDPE: Mw = 100,000–500,000 g/mol                         │
  │  UHMWPE:      Mw = 3,000,000–6,000,000 g/mol                     │
  │                                                                  │
  │  GEL-SPINNING PROCESS:                                           │
  │  1. Dissolve UHMWPE in solvent (very high viscosity)             │
  │  2. Extrude through spinnerets → gel fiber                       │
  │  3. Draw (stretch) fiber at high ratio (30:1 to 100:1)           │
  │  4. Drawing orients polymer chains nearly parallel to fiber axis │
  │  5. Solvent removed; highly crystalline (70–80%), aligned fiber  │
  │                                                                  │
  │  RESULT: Strength from polymer chain orientation, not crosslinks │
  │  Tensile: 2,400–3,600 MPa (fiber); ~1,200–2,400 MPa (rope)       │
  │  Modulus: 70–150 GPa (stiffer than steel per unit weight)        │
  └──────────────────────────────────────────────────────────────────┘

  GRADES (Dyneema):
  SK60:   Original grade; MBS ~2,500 MPa
  SK65:   Improved strength; MBS ~2,800 MPa
  SK75:   High performance; MBS ~3,100 MPa
  SK78:   Enhanced; used in rigging, ropes
  DM20:   Ultra-high modulus (stiffness focus)

  UNIQUE PROPERTIES:
  ┌──────────────────────────────────────────────────────────────────┐
  │  1. FLOATS: Density 0.97 g/cc — only HP fiber that floats in     │
  │     seawater. Critical for offshore moorings, throw lines.       │
  │                                                                  │
  │  2. CUT RESISTANCE: Very high (used in cut-resistant gloves)     │
  │                                                                  │
  │  3. CHEMICAL RESISTANCE: Excellent (acids, bases, solvents)      │
  │                                                                  │
  │  4. VERY LOW COEFFICIENT OF FRICTION: Surface is very slippery   │
  │     → knots slip; must use proper terminal methods               │
  │     → splices must be buried/locked (not standard tuck splice)   │
  └──────────────────────────────────────────────────────────────────┘

  LIMITATIONS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  UV DEGRADATION:                                                 │
  │  Without UV protection: yellowing/browning, strength loss        │
  │  Mechanism: UV breaks crystalline structure near surface         │
  │  Mitigation: Polyester or nylon braided cover provides shading   │
  │              UV-stabilized topcoat treatments available          │
  │  Service life outdoors (bare): 2–5 years typical                 │
  │  With polyester cover: 10+ years                                 │
  │                                                                  │
  │  TEMPERATURE LIMITATIONS:                                        │
  │  Softening point: ~130–150°C                                     │
  │  Service temperature: ≤ 70°C continuous (< 90°C)                 │
  │  At 70°C+: Creep increases significantly                         │
  │  At 150°C: Strength largely lost; fiber deforms                  │
  │  DO NOT USE near: engines, exhaust, welding, fire                │
  │                                                                  │
  │  CREEP:                                                          │
  │  At ambient: very low creep at reasonable loads (<20% MBS)       │
  │  At elevated temperature or high load: creep increases           │
  │  Offshore mooring: UHMWPE ropes stretch gradually under          │
  │    sustained ocean current load → need periodic re-tensioning    │
  └──────────────────────────────────────────────────────────────────┘

  SPLICE vs. SWAGE FOR UHMWPE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  STANDARD SWAGE: Fails — UHMWPE is too slippery for standard     │
  │    ferrule to grip without gripping compound                     │
  │                                                                  │
  │  BURIED SPLICE (Brummel or lock-stitch):                         │
  │  The standard for UHMWPE terminations.                           │
  │  One strand is passed through the center of the other and        │
  │  locked — under load, the friction lock INCREASES with load.     │
  │  Efficiency: 90–95% of rope MBS                                  │
  │                                                                  │
  │  DYNEEMA PROFESSIONAL SPLICE:                                    │
  │  Proprietary method with up to 16 bury passes                    │
  │  Achieves ~100% of rope MBS                                      │
  │  Required for: offshore mooring, structural applications         │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Aramid Fibers — Kevlar, Technora, Twaron

```
ARAMID CHEMISTRY
=================

  PARA-ARAMID (Kevlar, Twaron, Technora):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Polymer: Poly(p-phenylene terephthalamide) — PPTA               │
  │  Structure: Rigid aromatic rings connected by amide bonds        │
  │    (-CO-NH-) in the chain backbone                               │
  │                                                                  │
  │  WHY HIGH STRENGTH: Aromatic rings create rigid, rod-like        │
  │    polymer chains that align in liquid crystal solution before   │
  │    fiber formation → spinning from liquid crystal solution       │
  │    → very high molecular orientation in spun fiber               │
  │                                                                  │
  │  THERMAL STABILITY: Aromatic amide bonds stable to 450°C+        │
  │    (vs. UHMWPE: C-C bonds, weaken at 130°C)                      │
  └──────────────────────────────────────────────────────────────────┘

  ARAMID GRADES:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Kevlar 29:   Highest toughness and elongation; rope and armor   │
  │               MBS ~2,900 MPa; elongation 3.6%                    │
  │  Kevlar 49:   Higher modulus (stiffness), lower elongation       │
  │               MBS ~3,600 MPa; elongation 2.4%                    │
  │               Aerospace composite reinforcement (boats, planes)  │
  │  Technora:    Copolymer; better hydrolysis resistance, chemical  │
  │               resistance vs. Kevlar; slightly lower strength     │
  │               Preferred for rope in wet marine conditions        │
  └──────────────────────────────────────────────────────────────────┘

  KEY LIMITATIONS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  UV DEGRADATION (severe):                                        │
  │  Outdoor exposure without UV protection: strength loss in weeks  │
  │  Mechanism: UV breaks amide bonds (photolytic hydrolysis)        │
  │  Mitigation: Dark-colored polyester sheath (mandatory outdoors)  │
  │                                                                  │
  │  BENDING FATIGUE (severe):                                       │
  │  Kevlar 29 bending fatigue life: 100–200× fewer cycles than      │
  │    polyester at the same bend-over-diameter ratio                │
  │  Minimum sheave/pulley diameter: 40× rope diameter               │
  │  Do not use for: lines that run over blocks repeatedly           │
  │                   repeated coiling/uncoiling applications        │
  │                                                                  │
  │  GOOD FOR: Applications that don't bend repeatedly:              │
  │   Cut-resistant rope covers, structural stays, high-temp lines   │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Vectran — Liquid Crystal Polymer (LCP)

```
VECTRAN LCP PROPERTIES
=======================

  MANUFACTURER: Kuraray Co. (Japan)
  POLYMER: Poly(hydroxybenzoate-co-hydroxynaphthalate) — thermotropic LCP

  MANUFACTURING:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Melt-spun from liquid crystal polymer (unlike gel-spun UHMWPE   │
  │  or solution-spun Kevlar)                                        │
  │  Fiber is rigid-rod polymer → high modulus, high strength        │
  │  Post-thermal treatment increases strength further               │
  └──────────────────────────────────────────────────────────────────┘

  PERFORMANCE PROFILE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Tensile strength: 2,850–3,340 MPa (fiber)                       │
  │  Elongation: 3.3% at break                                       │
  │  Density: 1.41 g/cc (sinks)                                      │
  │  Creep: VERY LOW — the defining advantage of Vectran             │
  │    At 50% MBS, 100 hours: <0.1% creep extension                  │
  │    (Polyester: ~0.5%; Nylon: ~1.0% same conditions)              │
  │  UV resistance: Moderate (better than aramid, less than poly)    │
  │  Bending fatigue: Good (better than aramid, less than poly)      │
  │  Abrasion resistance: Good                                       │
  │  Chemical resistance: Good (hydrolysis-stable, unlike aramid)    │
  └──────────────────────────────────────────────────────────────────┘

  APPLICATIONS WHERE VECTRAN IS OPTIMAL:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Yacht standing rigging: Low creep → rig stays tuned           │
  │    longer without adjustment vs. polyester                       │
  │  ② Kite lines / control lines: Zero stretch + low creep          │
  │  ③ Marine mooring pendants: Sustained load without creep         │
  │  ④ Cargo nets, survival suits: Long-duration tension loads       │
  │  ⑤ Aerospace tethers: Space applications (low outgassing, low    │
  │    creep in thermal cycles)                                      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## PBO — Poly(p-phenylene-2,6-benzobisoxazole)

```
PBO (ZYLON) PROPERTIES
=======================

  MANUFACTURER: Toyobo Co. (Japan) — Brand: Zylon
  FIBER CLASS: Rigid-rod heterocyclic polymer

  PERFORMANCE (best-in-class):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Tensile strength: 5,800 MPa — HIGHEST of any commercial fiber   │
  │  Modulus: 180–270 GPa — stiffer than aramid and UHMWPE           │
  │  Elongation: 3.5% (similar to other high-performance fibers)     │
  │  Density: 1.56 g/cc (sinks)                                      │
  │  Heat resistance: Stable to 650°C (highest among HP fibers)      │
  └──────────────────────────────────────────────────────────────────┘

  CRITICAL WARNING — UV/MOISTURE DEGRADATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  PBO's most dangerous limitation:                                │
  │  UV exposure: 6 months outdoor exposure → 40–75% strength loss   │
  │  Moisture + UV: Hydrolytic degradation accelerated               │
  │  FATAL INCIDENT (2003): Parachute harness made from PBO          │
  │    webbing degraded from UV → failed under normal load           │
  │    → Death of user                                               │
  │  RESULT: PBO banned from safety applications where UV or         │
  │    moisture exposure possible unless fully sheathed in           │
  │    UV-blocking material                                          │
  │                                                                  │
  │  SAFE APPLICATIONS for PBO:                                      │
  │  ① Completely sheathed rope (sheath blocks all UV)               │
  │  ② Interior structural applications (no UV)                      │
  │  ③ Fire-proximity suits (heat, not UV)                           │
  │  ④ Aerospace where UV exposure analyzed and protected            │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Application Selection Table

| Application | Best Fiber | Second Choice | Avoid |
|-------------|-----------|---------------|-------|
| Racing yacht standing rigging | Vectran (low creep) | UHMWPE | Aramid (fatigue) |
| Offshore mooring | UHMWPE (floats + strength) | Polyester | PBO (UV) |
| Life safety rescue rope | Polyester | Nylon | UHMWPE (slippery), PBO (UV) |
| Dynamic climbing rope | Nylon | — | UHMWPE, Aramid, PBO |
| Cut-resistant rope cover | Aramid (Kevlar) | UHMWPE | Polyester |
| High-temperature rope | Aramid (Kevlar/Technora) | PBO (if protected) | UHMWPE (<130°C limit) |
| Weight-critical rigging | UHMWPE (strength/weight) | PBO (if sheathed) | Natural fibers |
| Long-term sustained tension | Vectran (ultra-low creep) | UHMWPE | Nylon |
| Throw bag (must float) | UHMWPE or PP | — | Any sinking fiber |

---

## Decision Cheat Sheet

| Performance Requirement | Fiber |
|------------------------|-------|
| Highest strength by weight | UHMWPE (15× steel by weight) |
| Buoyancy + high strength | UHMWPE (only HP fiber that floats) |
| Ultra-low creep, sustained tension | Vectran LCP |
| High temperature (>130°C) | Aramid (Kevlar/Technora) |
| Absolute highest tensile strength | PBO (Zylon) — must be UV-sheathed |
| Best bending fatigue resistance | Polyester (best among comparable) |
| Lowest cost among HP synthetics | Aramid (costs less than Dyneema or Vectran) |
| UV stability without sheath | Polyester (best UV of any synthetic) |

---

## Common Confusion Points

**Dyneema and Spectra are the same polymer, different brands.** Same UHMWPE fiber chemistry. DSM (now Avient) makes Dyneema; Honeywell makes Spectra. Performance is essentially equivalent between similar grades.

**Highest strength fiber (PBO) is also the most dangerous.** PBO's UV degradation is so severe and so invisible that it has caused fatalities. A PBO rope that has been inadvertently exposed to UV looks fine and tests fine on surface inspection but may have lost 60% of its rated strength. Never use PBO without verifiable UV protection history.

**Vectran beats Dyneema specifically for creep, not for strength.** UHMWPE is stronger per unit weight. Vectran is superior specifically where long-duration sustained load would cause creep elongation — yacht rigging tuning, permanent structural cables, long-term tensioned systems.

**"High-strength" fibers fail differently under dynamic loads.** UHMWPE, aramid, and Vectran have low elongation — they store very little energy. A suddenly released high-tension UHMWPE line has almost no rebound (unlike nylon which snaps back). This actually reduces snap-back injury risk compared to nylon mooring lines under sudden failure, but the break itself is fast (small elongation before failure).
