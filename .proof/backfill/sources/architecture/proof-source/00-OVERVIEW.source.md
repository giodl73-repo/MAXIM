---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/architecture/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/architecture/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:architecture:overview
kind: guide
module: architecture
section: architecture
title: Architecture as Discipline - Overview
status: source-custody
source_custody: partial
current_path: architecture/00-OVERVIEW.md
canonical_path: architecture/00-OVERVIEW.md
backsource_ids: [proof-backfill:architecture:00-overview, git-history:architecture:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Architecture as Discipline — Overview

## The Big Picture

Whole-building design considers performance objectives together. The
design team can assess how decisions about form, systems, accessibility,
and operation affect one another.
[@wbdgWholeBuilding].

Architecture sits at the intersection of four domains that rarely collaborate well. The tension between them is the discipline.

```
  ARCHITECTURE sits at the intersection of four domains:

  ART:
  +------------+
  | proportion |
  | light      |
  | beauty     |
  | meaning    |
  +------------+

  ENGINEERING:
  +--------------+
  | structure    |
  | thermal      |
  | acoustics    |
  | fire/safety  |
  +--------------+

  SOCIAL SCIENCE:
  +----------+
  | behavior |
  | culture  |
  | use      |
  | equity   |
  +----------+

  ECONOMICS:
  +--------------+
  | budget       |
  | schedule     |
  | ROI          |
  | real estate  |
  +--------------+

  None of these alone makes architecture.
  All four simultaneously is the architect's job.
```

Vitruvius wrote *De Architectura* (~15 BCE) and the organizing framework still holds:

```
  FIRMITAS           UTILITAS           VENUSTAS
  ----------------   ----------------   ----------------
  Structural         Functional         Beauty /
  Integrity          Purpose            Delight

  "Does it           "Does it           "Does it
  stand up?"         work?"             matter?"

  Engineering        Programming        Art + culture
  concern            concern            concern

  The building       The building       The building
  won't fall.        serves its         elevates the
                     purpose.           human spirit.
```

The triad has not been improved on in 2,000 years because it is complete: remove any leg and you lose something essential. A beautiful building that leaks is a failure (firmitas). A sound structure with wrong room sizes is a failure (utilitas). A functional box with no spatial quality is not architecture (venustas).

---

## The Six Actors

Every building project involves the same five roles regardless of scale.

```
THE PROJECT TEAM

  ARCHITECT:
    Leads design. Integrates all disciplines.
    Licensed, stamps drawings.

  STRUCTURAL ENGINEER:
    Sizes members: columns, beams, foundations.
    PE-stamps structural drawings.

  MEP ENGINEER:
    Mechanical, Electrical, Plumbing.
    40-60% of building cost. PE-stamps MEP drawings.

  CONTRACTOR:
    Builds. Manages subs, schedule, cost.

  All four feed into:

  CLIENT:
    Pays. Sets program. NOT the end user.

  Which serves:

  END USER:
    Occupies. Often not consulted.

  The client-user gap is architecture's most persistent failure mode.
  A developer builds offices for tenants they have never met.
  A hospital CEO designs for patients they will never be.
  An office VP commissions a data center for ops engineers
  who are brought in after design is locked.
```

---

## Professional Licensure

Architecture is tightly regulated. You cannot legally call yourself an "architect" or stamp drawings without a license in most jurisdictions.

### United States: the AXP/ARE Path

```
  EDUCATION              EXPERIENCE                EXAMINATION
  ---------              ----------                -----------
  5-yr B.Arch            AXP (Architectural        ARE 6.0
  or 4+2 yr M.Arch       Experience Program,       6 divisions:
                         formerly IDP)
  NAAB-accredited                                  1. Practice Mgmt
  professional degree    5,600+ hours across       2. Project Mgmt
  required               6 categories:             3. Programming &
                                                      Analysis
  (Non-NAAB path         Practice Management       4. Project Planning
  possible in some       Project Management           & Design
  states — longer        Programming & Analysis    5. Project Dev.
  experience required)   Site & Built Env.            & Documentation
                         Water/Env. Systems        6. Construction &
                         Construction &               Evaluation
                         Evaluation
                                                   Pass all 6 to be
                                                   eligible for
                                                   registration

  Then: State registration (each state is separate; reciprocity
  via NCARB certification available once first state is licensed)
```

### International Comparison

| Country | Licensing Body | Path |
|---------|---------------|------|
| **US** | State boards / NCARB | B.Arch/M.Arch + AXP (5,600 hrs) + ARE 6.0 |
| **UK** | ARB (statutory) + RIBA (professional) | Part 1 + Part 2 + Part 3 (7 years minimum) |
| **EU** | Varies; EU Directive 2005/36 mutual recognition | Typically 5+2 years academic + experience |
| **Canada** | CACB / provincial associations | M.Arch + EOCA experience record + exam |
| **Australia** | State ARBs + AACA | B.Arch + 2 yrs experience + AACA competency |
| **Japan** | Ministry of Land, Infrastructure, Transport | Class 1 Architect — notoriously rigorous exam |

The UK ARB/RIBA distinction: ARB is the statutory registration board (legal title protection). RIBA is the professional institute (chartered membership, CPD, conduct). You can be one without the other — but in practice most UK architects hold both.

---

## Scale and Cost Reality

Buildings are the most expensive, longest-lived artifacts humans create. This shapes everything about how architecture is practiced.

```
  COST RANGE (US construction, 2024)
  ===================================

  Garden shed             $50–100/sqft
  Single-family house     $200–500/sqft     (2,000 sqft = $500K)
  Mid-rise office         $250–450/sqft     (100,000 sqft = $35M)
  Hospital / medical      $1,000–2,500/sqft (500,000 sqft = $750M+)
  Laboratory / cleanroom  $1,500–5,000/sqft
  Data center             $10M–500M+        (power density determines cost)
  Performing arts center  $800–2,000/sqft   (acoustic spec drives cost)

  SERVICE LIFE
  ============
  Wood-frame residential     40–60 years
  Commercial steel/concrete  50–80 years
  Institutional / civic      75–150 years
  Historic / monumental      200–1,000+ years

  THE COST OF LATE DECISIONS
  ==========================
  Decision made in Programming     →  costs 1x to change
  Decision made in Schematic       →  costs 5–10x to change
  Decision made in Design Dev.     →  costs 20–50x to change
  Decision made in CDs             →  costs 100–200x to change
  Change made in construction      →  costs 500–1,000x+ (RFI + delay)

  This is the Boehm curve — same as software.
  Front-load the design, not the documentation.
```

---

## Architecture vs Adjacent Disciplines

```
+------------------------------------------------------------------+
|                  WHAT ARCHITECTURE IS NOT                        |
|                                                                  |
|  INTERIOR DESIGN          STRUCTURAL ENGINEERING                 |
|  ----------------         -----------------------                |
|  Finishes, furniture,     Calculates member sizes,               |
|  FF&E, space planning     foundation loads, connection           |
|  within existing shell.   details. PE-licensed.                  |
|  Some states protect      Signs and seals structural             |
|  "interior architect"     drawings. Different exam               |
|  title separately.        (PE, not ARE).                         |
|                                                                  |
|  CONSTRUCTION MGMT        URBAN PLANNING                         |
|  ----------------         ---------------                        |
|  Schedule, budget,        Land use, zoning, transportation,      |
|  subcontractor mgmt,      policy. AICP-certified.                |
|  RFI/submittal            City scale, not building scale.        |
|  processing.              Works in municipalities,               |
|  GC or CM firm role.      not design offices.                    |
|                                                                  |
|  MEP ENGINEERING          ARCHITECTURE-HISTORY                   |
|  ----------------         ---------------------                  |
|  Mechanical, electrical,  Documents, analyzes, critiques         |
|  plumbing, fire.          past buildings. Informs design         |
|  PE-licensed.             precedent but is not design            |
|  (see 04-BUILDING-        practice. (see architecture-           |
|  SYSTEMS.md)              history/ directory)                    |
+------------------------------------------------------------------+

  Architecture is the INTEGRATING discipline.
  The architect sets geometry, intent, and integration.
  Every other consultant works within that framework.
```

---

## Relationship to This Library

This `architecture/` directory covers design principles — HOW architecture works as a discipline. Adjacent directories cover the technical domains the architect must coordinate:

| Directory | Content | Relationship to Architecture |
|-----------|---------|------------------------------|
| `structural/` | Structural analysis, load calculations, material behavior | Architect sets geometry; SE sizes members within it |
| `hvac/` | Mechanical systems design | MEP engineer's domain; architect allocates space and routes |
| `construction-materials/` | Material properties, specifications | Architect selects; SE/MEP engineer specifies performance |
| `architecture-history/` | Historical styles, movements, precedent | Context and precedent — NOT covered here |

The principle: this directory is about the architect's decisions and methods. The adjacent directories are about the specialist engineering that supports those decisions.

---

## The Software Architecture Parallel

The term "software architect" was borrowed deliberately. The problems are isomorphic at a deep level:

```
  BUILDING ARCHITECTURE          SOFTWARE ARCHITECTURE
  =====================          =====================
  Program (space requirements)   Requirements / product brief
  Schematic Design               System design / ADRs
  Design Development             Detailed design / API contracts
  Construction Documents         Technical specification
  Construction                   Implementation / sprint
  Occupancy + POE                Production + monitoring

  Conway's Law (physical):       Conway's Law (Melvin Conway 1968):
  Organizations shape buildings  Teams design systems that mirror
  which in turn shape how        their communication structure.
  organizations work.

  "Big Ball of Mud" building     "Big Ball of Mud" (Foote & Yoder
  — no hierarchy, no clear       1997) — accumulation of expedient
  circulation, no program        patches; no coherent structure.
  logic. Common in renovated     Same failure mode, same name.
  buildings that accreted
  over decades.
```

Specific structural parallels:

```
  BUILDING ELEMENT               SOFTWARE ANALOGUE
  ----------------               -----------------
  Structural grid (column bay)   API contract / interface boundary
  Load path                      Call graph / dependency chain
  Shear wall (lateral force)     Rate limiter / circuit breaker
  Party wall (fire separation)   Service boundary / domain boundary
  Mechanical room                Infrastructure / platform layer
  Curtain wall (facade)          Presentation / API gateway layer
  Circulation corridor           Message bus / event stream
  Program adjacency matrix       Service dependency matrix
```

The software discipline borrowed the vocabulary because the cognitive challenge is identical: impose coherent order on a complex system that must satisfy simultaneous conflicting constraints, serve users who did not write the brief, remain maintainable for decades, and be extensible by people who were not involved in the original design.

---

## What Each File Covers

```
  00-OVERVIEW.md          ← You are here
  Architecture as discipline, Vitruvius triad, actors,
  licensure, scale, software parallel.

  01-SPATIAL-DESIGN.md
  Space as primary medium. Programming, adjacency, circulation,
  proportion systems, environmental psychology, Lynch imageability.

  02-STRUCTURAL-LOGIC.md
  Load paths, spanning systems, material behavior, lateral forces,
  structural expression. Data center structural context.

  03-ENVIRONMENTAL.md
  Passive design, daylighting, acoustics, energy modeling,
  Passivhaus, LEED/BREEAM/WELL, embodied carbon.

  04-BUILDING-SYSTEMS.md
  MEP integration, structural grids, facade systems,
  fire protection, BAS, BIM coordination.

  05-DESIGN-PROCESS.md
  AIA phases, BIM/Revit/IFC, parametric design,
  delivery methods, construction documents as specification.

  06-CONTEMPORARY-MOVEMENTS.md
  Parametric/computational, mass timber, biomimicry,
  adaptive reuse, prefabrication, biophilic design.

  07-URBAN-ARCHITECTURE.md
  Urban typologies, ground-floor activation, public space,
  TOD, climate resilience, tall buildings.
```

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Long-span open plan | Check span, load, vibration, depth, fire, services, steel/composite/PT options, and cost. | Longest span is not always the best floor system. |
| Seismic lateral resistance | Compare moment frame, braced frame, shear wall, ductility, stiffness, drift, and detailing. | Strength without ductility can be unsafe. |
| Hot-dry passive strategy | Use diurnal swing, thermal mass, night ventilation, solar control, and envelope airtightness. | Thermal mass helps only when nights cool enough to recharge it. |
| Hot-humid passive strategy | Prioritize shading, cross-ventilation, elevated floors, moisture control, and low thermal storage. | Mass can worsen comfort when humidity and warm nights dominate. |
| Speed of delivery | Compare design-build, CM-at-risk, procurement lead times, overlap risk, and decision authority. | Fast delivery shifts risk into early coordination. |
| Design-control priority | Use design-bid-build, complete documentation, mockups, QA, and change-control discipline. | Competitive bidding can save cost while slowing iteration. |
| Sustainability certification | Start in schematic design with energy target, envelope, materials, commissioning, and documentation. | Retroactive certification is expensive and usually shallow. |
| Adaptive reuse | Begin with structural assessment, code survey, hazardous materials, services, heritage, and program fit. | Existing constraints are design inputs, not late-stage surprises. |

---

## Cross-References

- `../architecture-history/00-OVERVIEW.md` gives the historical styles and movements behind contemporary design vocabulary.
- `../structural/00-OVERVIEW.md` explains the load paths, materials, and failure modes that architecture must coordinate with.
- `../urban-planning/00-OVERVIEW.md` connects buildings to zoning, transportation, land use, and public realm.

---

## Common Confusion Points

**"Architecture" vs "design" vs "planning"**: In professional usage, "architecture" is licensed building design (ARE). "Design" is generic. "Planning" is land-use and policy at city scale (AICP). These are three different professions with three different exams.

**Who stamps what**: The architect stamps architectural drawings. The PE stamps structural and MEP drawings. Neither stamps the other's work — professional liability is separated. On a large project, there may be 5–10 licensed professionals each stamping their own sheets.

**Design-build**: In design-build delivery, one entity contracts for both design and construction. The architect reports to the contractor, not the owner. This compresses schedule but shifts design authority. Common in industrial, data center, and housing construction.

**CDs are not the design**: Construction Documents document what has already been designed. Design happens in SD/DD. CDs are the contract document — the specification that the contractor bids against and builds from. Treating CDs as a design phase is a project management failure and a cost overrun waiting to happen.

**The client is not the user**: In commercial development, the building owner is the client. The tenants are the users. In healthcare, the hospital administration is the client. The patients and clinical staff are the users. The design process that does not solicit user input early produces buildings that work for the client's business model but fail the people who actually inhabit them.

**Scale confusion**: Architecture operates simultaneously at 1"=1/16" (site plan at 1:200) and full scale (door hardware detail at 1:1). The same project requires decisions at both ends. The VP who thinks only at the macro scale and delegates all the details will be surprised when the details fail.

See also [Public Square Design and Market Circulation](08-MARKET-SQUARE-CIRCULATION.md).

See also [Building Envelope Commissioning](09-BUILDING-ENVELOPE-COMMISSIONING.md).

See also [Commons Landscapes and Access Paths](10-COMMONS-ACCESS-PATHS.md).

See also [Terraced Paths at Villa d’Este](11-TERRACED-PATHS-AT-VILLA-DESTE.md).

See also [Industrial Landscape Reuse at Duisburg-Nord](12-DUISBURG-NORD-INDUSTRIAL-LANDSCAPE.md).

See also [Roof Drainage Inspection](20-ROOF-DRAINAGE-INSPECTION.md).

See also [Window Flashing and Water Paths](WINDOW-FLASHING-AND-WATER-PATHS.md).

See also [Paris Oasis Schoolyards as Designed Landscapes](PARIS-OASIS-SCHOOLYARD-LANDSCAPES.md).

See also [Timber Townhouses in Old Rauma](TIMBER-TOWNHOUSES-IN-OLD-RAUMA.md).

See also [Water in the Generalife Courtyards](WATER-IN-GENERALIFE-COURTYARDS.md).

- [Building enclosure control layers](BUILDING-ENCLOSURE-CONTROL-LAYERS.md)

- [Building insulation and thermal bridging](BUILDING-INSULATION-AND-THERMAL-BRIDGING.md)

See also [Landscape architecture](LANDSCAPE-ARCHITECTURE.md).

## Related reading

- [The building condition survey](THE-BUILDING-CONDITION-SURVEY.md)
