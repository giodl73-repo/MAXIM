---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/mechanical/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/mechanical/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:mechanical:overview
kind: guide
module: mechanical
section: mechanical
title: Mechanical Engineering - Landscape and Field Taxonomy
status: source-custody
source_custody: partial
current_path: mechanical/00-OVERVIEW.md
canonical_path: mechanical/00-OVERVIEW.md
backsource_ids: [proof-backfill:mechanical:00-overview, git-history:mechanical:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Mechanical Engineering — Landscape & Field Taxonomy

Machine elements are design contracts: gears are speed/torque transformers (gear ratio i = omega_1/omega_2 = T_2/T_1, with defined input/output contracts like an API), bearings are friction-reduction interfaces (replacing sliding friction mu~0.3 with rolling friction mu~0.001), and springs are energy storage contracts (F = kx with defined stiffness and fatigue life). Two topics not covered in the current module map but central to the field: **tribology** (friction, wear, lubrication — the practical science behind bearing and gear life, organized around the Stribeck curve from boundary to hydrodynamic regimes) and **mechanism synthesis** (designing linkages for prescribed motion paths, connected to state machine design through the Grashof condition).

## The Big Picture

Mechanical engineering is the discipline of **energy, matter, and motion** — how energy converts
between forms, how fluids and solids behave under load, and how machines are designed to last.
It underlies every physical system: power plants, aircraft engines, automotive drivetrains, HVAC
systems, manufacturing equipment, and the thermal management of your server racks.

```
+-------------------------------------------------------------------------+
|                    MECHANICAL ENGINEERING STACK                         |
+-------------------------------------------------------------------------+
|  ENERGY SCIENCE                                                         |
|  +--------------------+  +--------------------+                         |
|  |   THERMODYNAMICS   |  |   HEAT TRANSFER    |                         |
|  |  entropy, cycles,  |  |  conduction,       |                         |
|  |  exergy, combustion|  |  convection,       |                         |
|  +--------------------+  |  radiation, HX     |                         |
|                          +--------------------+                         |
+-------------------------------------------------------------------------+
|  CONTINUUM MECHANICS                                                    |
|  +--------------------+  +--------------------+                         |
|  |  FLUID MECHANICS   |  |  SOLID MECHANICS   |                         |
|  |  Navier-Stokes,    |  |  stress/strain,    |                         |
|  |  pipe/external/    |  |  failure, fatigue, |                         |
|  |  compressible,     |  |  FEA               |                         |
|  |  turbomachinery    |  +--------------------+                         |
|  +--------------------+                                                 |
+-------------------------------------------------------------------------+
|  DESIGN & MANUFACTURING                                                 |
|  +--------------------+  +--------------------+                         |
|  |  MACHINE DESIGN    |  |  MANUFACTURING     |                         |
|  |  gears, bearings,  |  |  machining, casting|                         |
|  |  shafts, springs,  |  |  forming, welding, |                         |
|  |  fasteners         |  |  AM, tolerances    |                         |
|  +--------------------+  +--------------------+                         |
+-------------------------------------------------------------------------+
```

---

## Module Map

| Module | Core Topic | Key Equations | Real-World Anchor |
|--------|-----------|---------------|-------------------|
| `01-THERMODYNAMICS` | Energy conversion, cycles | dU=δQ−δW, η=1−Tc/Th | Steam turbines, gas turbines, refrigerators |
| `02-FLUID-MECHANICS` | Flow behavior | Navier-Stokes, Bernoulli | Pipe networks, aircraft, pumps |
| `03-HEAT-TRANSFER` | Heat flow modes | Fourier, Newton cooling, S-B | Heat exchangers, fins, GPU cooling |
| `04-MACHINE-DESIGN` | Stress, fatigue, elements | von Mises, Goodman, Hertz | Gears, shafts, bearings, bolts |
| `05-MANUFACTURING` | Making parts | Tolerances, GD&T | CNC machining, casting, AM |

---

## Governing Equations — The Short List

```
THERMODYNAMICS               FLUID MECHANICS               SOLID MECHANICS
─────────────────            ─────────────────             ─────────────────
First law:                   Continuity:                   Hooke's law:
  dU = δQ − δW                ∂ρ/∂t + ∇·(ρv) = 0           σ = Eε

Second law:                  Navier-Stokes:                Equilibrium:
  ΔS_isolated ≥ 0             ρ(∂v/∂t + v·∇v) =            ∇·σ + f = 0
                               −∇p + μ∇²v + ρg
Ideal gas:                                                 von Mises:
  pV = nRT                   Bernoulli:                      σ_vm = √(σ₁²+σ₂²-σ₁σ₂)
                               p + ½ρv² + ρgz = const
Carnot limit:
  η_max = 1 − Tc/Th          Reynolds number:
                               Re = ρvL/μ
```

The Carnot efficiency applies to a reversible heat engine operating between two
reservoirs. Use absolute temperatures for Tc and Th. The entropy inequality in
the table refers to an isolated system. [@openstaxThermo, §§4.5–4.6]

The Bernoulli expression shown is constant along a streamline in steady,
incompressible, inviscid flow under gravity. Use an energy balance that includes
losses when pipe friction matters. [@openstaxBernoulli, §14.6]

---

## Dimensionless Numbers — The Universal Language

| Number | Formula | Meaning | Domain |
|--------|---------|---------|--------|
| Reynolds (Re) | ρvL/μ | Inertia/viscous | Fluid flow transition |
| Mach (Ma) | v/a | Flow/sound speed | Compressible flow |
| Nusselt (Nu) | hL/k | Conv/cond heat transfer | Forced convection |
| Prandtl (Pr) | c_p μ/k | Momentum/thermal diffusivity | Heat transfer |
| Grashof (Gr) | gβΔTL³/ν² | Buoyancy/viscous | Natural convection |
| Fourier (Fo) | αt/L² | Thermal diffusion time | Transient conduction |
| Strouhal (St) | fL/v | Oscillation frequency | Vortex shedding |
| Weber (We) | ρv²L/σ | Inertia/surface tension | Droplets, sprays |
| Damköhler (Da) | τ_flow/τ_rxn | Transport/reaction | Combustion, reactors |

---

## The Four Fundamental Laws of Thermodynamics

```
ZEROTH LAW: If A≡B and B≡C thermally, then A≡C → temperature as property

FIRST LAW:  Energy is conserved
            dE = δQ − δW       (closed system)

SECOND LAW: Entropy change of an isolated system ≥ 0
            dS_universe ≥ 0   (equality only for reversible)

THIRD LAW:  S → 0 as T → 0 K  (perfect crystal)
            → absolute entropy reference exists
```

For a closed system, total energy `E` includes internal, kinetic, and
potential energy. For steady flow through a fixed control volume with one
inlet, one outlet, and uniform conditions at each port, use this rate
balance. [@mitControlVolumeEnergy, §2.5]

```
  Q̇ − Ẇ = ṁ [ (h₂ − h₁) + (V₂² − V₁²)/2 + g(z₂ − z₁) ]
```

Heat into the control volume and non-flow work out are positive. Specific
enthalpy `h` already includes pressure work associated with mass crossing
the boundary. Each term in brackets has units of J/kg, so multiplying by
mass flow in kg/s gives watts.

**Example.** An adiabatic nozzle has no shaft work and negligible elevation
change. If its inlet speed is 20 m/s and its specific enthalpy falls by
1.0 kJ/kg, its outlet speed is about 49 m/s. The increase in kinetic energy
per kilogram equals the loss in enthalpy per kilogram.

---

## Continuum Hypothesis

Continuum mechanics models properties such as density and velocity as
fields. For a gas, the Knudsen number `Kn = λ/L` compares the molecular
mean free path `λ` with a characteristic flow length `L`, such as a
channel width. The usual no-slip continuum model is a starting point when
`Kn` is below about 0.01. Slip corrections can matter as `Kn` rises, and
more rarefied flow can call for a kinetic model. [@nasaRarefiedGasRegimes, PDF p. 18]

**Example.** Using a mean free path of about 70 nm for room-temperature
air at atmospheric pressure, a 1 μm channel gives `Kn ≈ 0.07`. A 100 μm
channel gives `Kn ≈ 0.0007` under the same gas conditions. Check wall slip
in the smaller channel. [@cernVacuumSystems, slide 8]

For a fluid model of a conducting plasma, see
[Magnetohydrodynamics](../physics/06-MHD.md).

---

## Connections to Computing

| ME Concept | CS/Math Analog | Why It Matters |
|-----------|-------------------|----------------|
| Finite Element Analysis (FEA) | Sparse linear system Kx = F (Cholesky, CG solvers) | Same numerical linear algebra from MIT |
| Vibration mode analysis | Eigenvalue decomposition of stiffness/mass matrices | Natural frequencies = eigenvalues; mode shapes = eigenvectors |
| CFD (Navier-Stokes) | PDE discretization on mesh → same numerics as 19-NUMERICAL-METHODS.md | N-S is the canonical nonlinear PDE |
| Gear ratio | Type-safe transformation: torque in / speed out, power conserved | Functional contract with defined I/O |
| PID control | Transfer function H(s) in Laplace domain → see control-theory/ | Feedback loops identical to software control |
| Tolerance stack-up | RSS error budgeting in distributed systems | Statistical composition of independent errors |
| Fatigue life prediction | Reliability models, survival analysis, MTBF | Same probabilistic failure framework |
| Turbulence closure models | Regularization of ill-posed systems (more unknowns than equations) | k-epsilon is a regularization strategy |

---

## Decision Guide — Which Module?

```
WHAT'S YOUR QUESTION?
        │
        ├─ Energy conversion, efficiency, what's the maximum work?
        │   └─► 01-THERMODYNAMICS
        │
        ├─ How does fluid flow — pressures, velocities, pipe networks?
        │   └─► 02-FLUID-MECHANICS
        │
        ├─ How much heat moves and how fast?
        │   └─► 03-HEAT-TRANSFER
        │
        ├─ Will this part fail? How long will it last? What size shaft?
        │   └─► 04-MACHINE-DESIGN
        │
        └─ How is it made? Tolerances, processes, quality?
            └─► 05-MANUFACTURING
```

See also [Dimensional Analysis and Nondimensional Groups](../physics/11-DIMENSIONLESS-GROUPS.md).

See also [Tolerance Stacks and Assembly Fit](07-TOLERANCE-STACKS-AND-ASSEMBLY-FIT.md).

See also [Vibration Isolation and Resonance](../physics/12-VIBRATION-ISOLATION-AND-RESONANCE.md).

See also [How an Axe Handle Fits Its Head](08-AXE-HANDLE-FIT.md).

## Forces and motion in worked examples

- [Impulse when a ball rebounds from a wall](IMPULSE-WHEN-A-BALL-REBOUNDS-FROM-A-WALL.md)
- [Support forces on a loaded beam](SUPPORT-FORCES-ON-A-LOADED-BEAM.md)
- [The contact point of a rolling wheel](THE-CONTACT-POINT-OF-A-ROLLING-WHEEL.md)
- [Angular momentum about a fixed axis](ANGULAR-MOMENTUM-ABOUT-A-FIXED-AXIS.md)
- [Work done in stretching a spring](WORK-DONE-IN-STRETCHING-A-SPRING.md)
