---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 05-SYSML.md or promote .proof/backfill/sources/systems-engineering/proof-source/05-SYSML.source.md after review"
proof_original: "05-SYSML.md"
proof_repair_command: "proof backfill 05-SYSML.md --output-source .proof/backfill/sources/systems-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:systems-engineering:sysml
kind: guide
module: systems-engineering
section: systems-engineering
title: SysML: Systems Modeling Language
status: source-custody
source_custody: partial
current_path: systems-engineering/05-SYSML.md
canonical_path: systems-engineering/05-SYSML.md
backsource_ids: [proof-backfill:systems-engineering:05-sysml, git-history:systems-engineering:05-sysml]
concepts: [sysml]
root_concepts: [sysml]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# SysML: Systems Modeling Language

## The Big Picture

SysML can represent requirements, structure, behavior, and relationships among system parameters [@systems-engineering-source-05].

SysML (Systems Modeling Language) is a general-purpose visual modeling language for systems engineering. It is a profile (restricted extension) of UML 2.x adapted for SE — retaining some UML diagrams, modifying others, and adding new ones specific to systems engineering.

```
SYSML vs UML
──────────────────────────────────────────────────────────────────
UML (Unified Modeling Language):
  Designed for software systems modeling
  14 diagram types, software-centric

SysML (subset + extensions of UML):
  Reuses 7 of UML's 14 diagrams (with modifications)
  Adds 2 new diagram types (Requirements, Parametric)
  Designed for systems (hardware, software, humans, procedures)

SysML is standardized by OMG (Object Management Group)
Current version: SysML 1.x (mature)
  SysML 2.0 (major revision in progress, pure model, no diagram focus)

SYSML DIAGRAM TAXONOMY
──────────────────────────────────────────────────────────────────
  SysML diagrams partition into three families:

  Behavior diagrams:   act, seq, stm, uc
  Structure diagrams:  bdd, ibd, pkg
  Cross-cutting:       req (requirements), par (parametric)
```

---

## SysML Diagram Types

If you know UML class diagrams, the bdd notation is immediately familiar — composition diamonds, generalization triangles, compartmented boxes. But "block" is not "class": a block represents a physical or logical system element (a pump, a sensor, a subsystem), not a software type. The compartments are values (typed properties like mass, power), parts (contained sub-blocks), and flow ports (what crosses the boundary), rather than fields and methods. Read bdd as "the physical system's class diagram."

### Block Definition Diagram (bdd) — Structure

```
BLOCK DEFINITION DIAGRAM
──────────────────────────────────────────────────────────────────
The "class diagram" equivalent for systems.
Shows: blocks (system elements), their properties, and relationships.

  bdd [Package] Vehicle [Vehicle Structure]
  ┌─────────────────────────────────────────┐
  │ «block»                                 │
  │ Vehicle                                 │
  ├─────────────────────────────────────────┤
  │ values:                                  │
  │   mass: kg = 1500                        │
  │   maxSpeed: m/s                          │
  ├─────────────────────────────────────────┤
  │ parts:                                  │
  │   engine: Engine [1]                    │
  │   transmission: Transmission [1]        │
  │   wheels: Wheel [4]                     │
  └─────────────────────────────────────────┘
         |  composition (filled diamond) -> Engine
         |  inheritance: Vehicle (general) -> Car (specialization)

Composition ◆: part cannot exist without whole
Aggregation ◇: part can exist independently
Association  : relationship
Generalization ◁: specialization (subtype)
```

### Internal Block Diagram (ibd) — Internal Structure

```
INTERNAL BLOCK DIAGRAM
──────────────────────────────────────────────────────────────────
Shows the INTERNAL structure of a specific block:
  - Parts (internal components)
  - Connectors (how parts connect)
  - Ports (connection points on block boundary)
  - Flow specifications (what flows through connections)

  ibd [Block] Aircraft [Internal Structure]
  ┌──────────────────────────────────────────────────────────────┐
  │ :Aircraft                                                    │
  │  ┌──────────┐   fuel   ┌────────────┐  power ┌──────────┐    │
  │  │:Fuel     ├──────────►:Propulsion │ ──────►│:Avionics │  │
  │  │System   │           │           │         │          │  │
  │  └──────────┘  thrust  └─────┬──────┘         └──────────┘  │
  │                              │                               │
  │                              ▼ thrust                        │
  │  ┌──────────┐         ┌──────────────┐                      │
  │  │:Flight   │◄────────│:Structures   │                      │
  │  │Control   │ loads   │              │                      │
  │  └──────────┘         └──────────────┘                      │
  └──────────────────────────────────────────────────────────────┘

Ports: proxy port (delegates to part), full port (own behavior)
Flow ports: specify direction and type of flow (energy, material, data)
```

### Package Diagram (pkg) — Namespace Organization

```
PACKAGE DIAGRAM
──────────────────────────────────────────────────────────────────
Organizes model elements into namespaces (like Java packages).
Shows dependencies between packages.

  pkg [Model] SystemModel [Architecture]
  ┌──────────────────────────────────────┐
  │ «package»  «package»  «package»      │
  │ Structure  Behavior   Requirements   │
  │ ─────────  ─────────  ────────────   │
  │ Aircraft   MissionOps SysReqs        │
  │   ├─bdd    ├─act      ├─req          │
  │   ├─ibd    ├─seq      └─par          │
  │   └─pkg    └─stm                     │
  └──────────────────────────────────────┘

Use cases: grouping related elements, access control,
reuse (import one package into another)
```

### Use Case Diagram (uc) — External Behavior

```
USE CASE DIAGRAM
──────────────────────────────────────────────────────────────────
Same concept as UML use cases — actors and system interactions.

  uc [Package] MissionSystem [Mission Scenarios]
  Operator actor uses cases:
    Navigate to target
    Monitor system health
    Communicate with HQ

  HQ actor uses cases:
    Transmit mission orders
    Receive status reports

  Extend / Include relationships connect related use cases.
```

### Activity Diagram (act) — Behavior / Process Flow

```
ACTIVITY DIAGRAM
──────────────────────────────────────────────────────────────────
Shows flow of control and data across activities.
Used for: operational scenarios, process models, data flows.

  act [Activity] StartupSequence [System Startup]
       ┌──────────────────────────────────┐
       │         ● (start)                │
       │         │                        │
       │    [Power on]                    │
       │         │                        │
       │  ┌──────▼──────┐                 │
       │  │Initialize BIT│ (built-in test) │
       │  └──────┬───────┘                │
       │         │                        │
       │    [BIT passed?]                 │
       │       /    \                     │
       │     Yes    No                   │
       │      │      │                   │
       │  [Continue] [Fault→Ground]       │
       │      │                          │
       │      ● (end)                    │
       └──────────────────────────────────┘

Object flow: data passed between activities
Control flow: sequence of activities
Swim lanes: which actor/block performs each activity
```

### Sequence Diagram (sd) — Message Interaction

```
SEQUENCE DIAGRAM
──────────────────────────────────────────────────────────────────
Shows time-ordered sequence of messages between system elements.
Directly equivalent to UML sequence diagram.

  sd [Interaction] SensorDataFlow [GPS Update Cycle]
  Lifelines: :GPSSensor, :NavProcessor, :FlightController.
  Messages flow left to right:
    GPSSensor   --(GPS frame)-->  NavProcessor       (every 1 Hz)
    NavProcessor --(pos, vel, time)--> FlightController (computed in <10 ms)
    FlightController internally issues servo commands.

Combined fragments: loop, opt (optional), alt (conditional),
  par (parallel), break (exception exit)
Duration constraints: labels specify timing requirements
```

### State Machine Diagram (stm) — Discrete States

```
STATE MACHINE DIAGRAM
──────────────────────────────────────────────────────────────────
Shows states of a block and transitions between them.
Used for: lifecycle states, mode management, protocol modeling.

  stm [Block] Aircraft [Flight Mode States]

  States and transitions:
    GROUND (init, check)
      -- takeoff clearance received / throttle up -->
    CLIMB
      -- altitude reached -->
    CRUISE
      -- descent -->
    APPROACH / LANDING
      -- touchdown -->
    terminal.

  Engine flame-out at any time -> EMERGENCY.

Entry/exit actions on states
Guard conditions [in brackets] on transitions
Internal transitions: events that don't change state
```

### Requirements Diagram (req) — New in SysML

```
REQUIREMENTS DIAGRAM
──────────────────────────────────────────────────────────────────
Unique to SysML (not in UML).
Shows requirements and their relationships visually.

  req [Package] SystemRequirements [Top Level]
  ┌───────────────────────────────────────────────────────────────┐
  │ «requirement»                «requirement»                    │
  │ System Capabilities          Performance                      │
  │   id="REQ-SYS-001"           id="REQ-SYS-010"                 │
  │   text="The system shall     text="The system shall           │
  │   support 6000nm range"      detect targets at ≥50km"         │
  │                                         │                     │
  │ «deriveReqt»          «containment»     │ «refine»            │
  │ id="REQ-FUEL-005"     │                 ▼                     │
  │ text="Fuel system     ▼        «requirement»                  │
  │ shall have 20 ton     [child   Detection Range                │
  │ capacity"             reqs]    id="REQ-SEN-001"               │
  └───────────────────────────────────────────────────────────────┘

Relationships:
  «deriveReqt»:    requirement derived from another (design choice)
  «refine»:        requirement refined by model element (design)
  «satisfy»:       block satisfies requirement
  «verify»:        test case verifies requirement
  «trace»:         general traceability (no formal semantics)
  «containment»:   hierarchy (parent-child requirement)
```

### Parametric Diagram (par) — Constraints / Analysis

```
PARAMETRIC DIAGRAM
──────────────────────────────────────────────────────────────────
Unique to SysML (not in UML).
Shows mathematical/constraint relationships between value properties.
Used to capture performance models, equations, analyses.

  par [Block] VehicleDynamics [Range Equation]
  ┌─────────────────────────────────────────────────────────────┐
  Breguet range equation links inputs to range R:
    Inputs: L/D ratio, SFC, initial weight W0, final weight W1.
    Equation: R = (V/SFC) * (L/D) * ln(W0/W1).
    Output: range R in nautical miles.

Connects value properties via constraint blocks
Enables parametric analysis within the model
Can be linked to external simulation tools (Simulink, MATLAB)
```

---

## SysML Tools

| Tool | Vendor | Notes |
|------|--------|-------|
| Cameo Systems Modeler | Dassault Systèmes (No Magic) | Industry standard, full SysML 1.x |
| Rhapsody | IBM | Strong code/simulation integration |
| Enterprise Architect | Sparx Systems | Lower cost, broad use |
| Capella | Eclipse (Thales) | Open source, ARCADIA methodology |
| Papyrus | Eclipse Foundation | Open source, SysML plugin |
| Atoll | PTC (Integrity) | PLM integration |
| Siemens Teamcenter | Siemens | Full PLM + MBSE integration |

---

## Stereotypes and Tagged Values

SysML (and UML generally) extends base notation via stereotypes:

```
STEREOTYPE SYNTAX
──────────────────────────────────────────────────────────────────
«block»         : a system element (physical or logical)
«flowSpecification» : type of flow on a flow port
«constraint»    : mathematical constraint in parametric diagram
«requirement»   : a requirement element
«testCase»      : a test case (verifies a requirement)
«rationale»     : justification for a modeling decision
«view»          : a filtered perspective on the model

Tagged values (additional attributes):
  {id = "REQ-001", text = "...", status = "approved", ...}
```

---

## MBSE Relationship

SysML is the notation. MBSE is the methodology. The model built in SysML IS the design documentation — not an auxiliary diagram. See 08-MBSE.md for how the model replaces documents in MBSE practice.

---

## Decision Cheat Sheet

| I want to show... | Diagram type |
|-------------------|-------------|
| What parts make up a system | Block Definition Diagram (bdd) |
| How internal parts connect and communicate | Internal Block Diagram (ibd) |
| How users interact with the system | Use Case Diagram (uc) |
| Sequence of messages between elements | Sequence Diagram (sd) |
| System states and mode transitions | State Machine Diagram (stm) |
| Operational flow (activities, branches) | Activity Diagram (act) |
| Requirements and their relationships | Requirements Diagram (req) |
| Math relationships between parameters | Parametric Diagram (par) |
| How model elements are organized | Package Diagram (pkg) |

---

## Common Confusion Points

**SysML is not UML**: SysML reuses UML syntax but has different semantics. A SysML block is NOT the same as a UML class. Blocks don't have constructors/destructors — they model physical entities. A SysML port is not a UML interface. Reading UML books to learn SysML gives you the wrong mental model.

**ibd vs bdd**: The bdd defines TYPES (like a class definition). The ibd shows INSTANCES within a context (like an object diagram). A bdd shows "Car has an Engine part." An ibd shows "this specific Car instance has this specific Engine instance connected by this fuel line."

**Parametric diagrams need constraint blocks**: You cannot just draw equations in a parametric diagram — constraint blocks must be defined in a bdd first, then instantiated in the par. The notation is precise about the distinction between type (bdd constraint block) and instance (par binding).

**Stereotypes are not tags**: A stereotype (<<block>>) is a metaclass extension — it classifies the element type. A tagged value {status="approved"} is a property of the element. They are syntactically similar in diagrams but semantically different in the metamodel.

**SysML 2.0 is a breaking change**: SysML 2.0 (OMG in progress, 2024+) replaces the UML-profile approach with a dedicated kernel. Models will NOT be backward compatible with SysML 1.x. For current programs, use SysML 1.6 (the current stable version). Migration path from 1.x to 2.0 is being developed by tool vendors.
