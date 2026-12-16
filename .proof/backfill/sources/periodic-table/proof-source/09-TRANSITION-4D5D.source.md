---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 09-TRANSITION-4D5D.md or promote .proof/backfill/sources/periodic-table/proof-source/09-TRANSITION-4D5D.source.md after review"
proof_original: "09-TRANSITION-4D5D.md"
proof_repair_command: "proof backfill 09-TRANSITION-4D5D.md --output-source .proof/backfill/sources/periodic-table/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:periodic-table:transition-4d5d
kind: guide
module: periodic-table
section: periodic-table
title: 4d and 5d Transition Metals - Y–Cd, Hf–Hg, and the Platinum Group
status: source-custody
source_custody: partial
current_path: periodic-table/09-TRANSITION-4D5D.md
canonical_path: periodic-table/09-TRANSITION-4D5D.md
backsource_ids: [proof-backfill:periodic-table:09-transition-4d5d, git-history:periodic-table:09-transition-4d5d]
concepts: [transition, 4d5d]
root_concepts: [transition, 4d5d]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 4d and 5d Transition Metals — Y–Cd, Hf–Hg, and the Platinum Group

## The Big Picture

The second and third-row transition metals are where the chemistry intensifies: higher oxidation
states, stronger metal-metal bonds, relativistic effects, and the rarest/most valuable metals on Earth.

```
4d SERIES (Period 5):
  Z   Symbol   Config              Notable for
  ────────────────────────────────────────────────────────────────────────────
  39  Y        [Kr] 4d¹ 5s²       Garnet lasers (YAG), phosphors
  40  Zr       [Kr] 4d² 5s²       Nuclear cladding, zirconia (ZrO₂), hafnium-free Zr
  41  Nb       [Kr] 4d⁴ 5s¹ *     Superalloy alloying, Nb-Ti superconductor
  42  Mo       [Kr] 4d⁵ 5s¹ *     Highest-strength metal, unique N₂ fixation biology
  43  Tc       [Kr] 4d⁵ 5s²       Only element Z<83 with no stable isotopes; medical imaging
  44  Ru       [Kr] 4d⁷ 5s¹ *     Pd-coupling catalysis, bipyridyl photochemistry
  45  Rh       [Kr] 4d⁸ 5s¹ *     Catalytic converters, Wilkinson's catalyst
  46  Pd       [Kr] 4d¹⁰ *        Cross-coupling (Nobel 2010), H₂ absorption
  47  Ag       [Kr] 4d¹⁰ 5s¹      Highest conductivity, photography, antimicrobial
  48  Cd       [Kr] 4d¹⁰ 5s²      CdTe solar cells, quantum dots, Ni-Cd batteries, toxic

5d SERIES (Period 6):
  72  Hf       [Xe] 4f¹⁴ 5d² 6s²  High-k gate dielectric (HfO₂), nuclear absorber
  73  Ta       [Xe] 4f¹⁴ 5d³ 6s²  Capacitors, medical implants, corrosion resistance
  74  W        [Xe] 4f¹⁴ 5d⁴ 6s²  Highest melting point, filaments, cutting tools
  75  Re       [Xe] 4f¹⁴ 5d⁵ 6s²  Jet engine superalloys, petroleum reforming catalyst
  76  Os       [Xe] 4f¹⁴ 5d⁶ 6s²  Densest element (22.59 g/cm³), biological staining
  77  Ir       [Xe] 4f¹⁴ 5d⁷ 6s²  Spark plugs, K-Pg boundary iridium anomaly, OLED
  78  Pt       [Xe] 4f¹⁴ 5d⁹ 6s¹  Catalytic converters, cisplatin, fuel cells, standard
  79  Au       [Xe] 4f¹⁴ 5d¹⁰ 6s¹ Currency, electronics, unique relativistic color
  80  Hg       [Xe] 4f¹⁴ 5d¹⁰ 6s² Only liquid metal at STP, toxicity, thermometers

  * Exceptions to standard 5s² filling
```

---

## Relativistic Effects — Why Au Is Yellow and Hg Is Liquid

Relativistic changes in gold’s electronic structure contribute to its distinctive optical absorption and yellow color [@pt-pyykko-gold].

Heavy elements (Z > ~70) require relativistic quantum mechanics to explain their properties.
The "standard" chemistry intuition fails here.

```
THE RELATIVISTIC EFFECT:

  For electron in 1s orbital of hydrogen-like atom:
  v/c ≈ Z/137 (velocity as fraction of speed of light)

  At Z = 79 (Au): v/c ≈ 0.58 → Lorentz factor γ ≈ 1.22
  Relativistic mass increase → effective Bohr radius contracts

  CONSEQUENCES:
  ┌─────────────────────────────────────────────────────────────────┐
  │  1. s and p orbitals contract and stabilize (direct effect)     │
  │     → 6s orbital in Au/Hg/Tl contracts significantly            │
  │                                                                 │
  │  2. d and f orbitals expand (indirect effect — s/p better       │
  │     screen nucleus → d/f feel less nuclear charge)              │
  │                                                                 │
  │  3. Spin-orbit coupling increases dramatically with Z           │
  └─────────────────────────────────────────────────────────────────┘

WHY GOLD IS YELLOW:
  Non-relativistic Au: 5d → 6s transition would be in UV (invisible)
  Relativistic Au: 6s contracts and stabilizes; 5d expands and destabilizes
  → Energy gap 5d→6s DECREASES → transition moves from UV into visible blue range (~450 nm)
  → Au absorbs blue light → reflects yellow/orange → appears yellow
  Silver and copper: d→s transition in UV for Ag, just barely absorbs blue for Cu (explains copper's reddish tint)

WHY MERCURY IS LIQUID:
  Non-relativistic Hg: would be a solid metal (like Cd above it)
  Relativistic Hg: 6s orbital contracts dramatically → 6s² filled pair strongly stabilized
  → Very hard to promote 6s electrons into bonding → weak metallic bonding
  → Much lower cohesive energy → low melting point (−38.8°C)
  This is literally relativistic quantum mechanics observable on a kitchen bench.
```

---

## Tungsten (W, Z=74) — Extreme Properties

```
PROPERTIES:
  Melting point: 3422°C ← highest of any element (more than 3× iron)
  Boiling point: 5555°C
  Density: 19.3 g/cm³ (similar to gold)
  Tensile strength at 1000°C: better than most metals at room temperature
  Thermal expansion coefficient: very low (matched to glass → ideal for glass-to-metal seals)

APPLICATIONS:

INCANDESCENT BULBS (historical):
  W filament in inert gas (Ar): heated to ~2700-3000°C → blackbody radiation (visible + IR)
  Halogen bulbs: add trace I₂ or Br₂ → halogen cycle regenerates W to filament
  (W evaporates → W + I₂ → WI₂ near cooler glass → WI₂ decomposes back to W at filament)
  Allows higher filament temp → brighter, more efficient

SEMICONDUCTOR CONTACTS:
  W fills vias (contacts between transistor layers) in CMOS:
  - Chemical vapor deposition: WF₆ + 3 H₂ → W + 6 HF
  - High melting point → stable during subsequent high-T processing
  - TiN adhesion/barrier layer under W

CUTTING TOOLS (WC — tungsten carbide):
  WC + Co binder → cemented carbide ("carbide tooling")
  WC: hardness 9.5 Mohs (just below diamond), mp 2870°C
  Co matrix: tough, holds WC grains together
  Used in: drill bits, end mills, mining tools, armor-piercing penetrators
  Density ~15 g/cm³ → also used as non-toxic rifle bullet substitute (replacing Pb)

SUPERALLOYS:
  W-Re alloys: turbine blade root materials, heating elements in furnaces
  Re additions to W → reduces ductile-brittle transition temperature (rhenium effect)
```

---

## Molybdenum (Mo, Z=42) — Unique Biology

### The Nitrogen Fixation Connection

```
NITROGENASE — THE ONLY BIOLOGICAL N₂ FIXER:
  N₂ + 8H⁺ + 8e⁻ + 16 ATP → 2 NH₃ + H₂ + 16 ADP + 16 Pᵢ

  FeMo-cofactor (FeMoco): [Mo-7Fe-9S-C-homocitrate]
  N₂ binds to the Mo (or adjacent Fe — still debated) and is reduced stepwise:
  N₂ → N₂H₂ → N₂H₄ → 2 NH₃

  Mo is the ONLY metal known to fix atmospheric N₂ in biology
  (There are Fe-only and V-Fe nitrogenases but Mo is most abundant and efficient)
  When Mo is scarce, organisms can switch to V-nitrogenase (marine cyanobacteria)

  This means: Mo availability in ancient oceans may have limited biological N fixation
  → linked to early Earth biogeochemistry and rise of complex life
```

### Molybdenum Industrial Uses

```
STEEL ALLOYING:
  Mo increases high-temperature strength (hot hardness), hardenability, and creep resistance
  316L stainless: 2-3% Mo → chloride pitting resistance (critical in marine/medical environments)
  H13 tool steel: 1.5% Mo → die casting dies, hot work tools
  AISI 4140: 0.15-0.25% Mo → oil country tubular goods (OCTG), gears, shafts

MoS₂ (LUBRICANT):
  Layer structure like graphite → easily shear → low friction coefficient (0.03-0.08)
  Stable to 350°C in air, 800°C in vacuum/inert → used where oil fails
  Aerospace bearings, rifle breech mechanisms, anti-seize compounds
  "Molykote" brand solid lubricant

Mo IN PETROLEUM REFINING:
  Hydrodesulfurization (HDS): remove S from crude oil → prevent SO₂ emissions
  Catalyst: CoMoS or NiMoS on Al₂O₃ support
  C-S bonds cleaved: R-SH + H₂ → R-H + H₂S (then H₂S → S by Claus process)
  ~95% of world's diesel is hydrotreated — Mo essential to low-sulfur fuels
```

---

## Technetium (Tc, Z=43) — No Stable Isotopes

```
FIRST ARTIFICIALLY PRODUCED ELEMENT:
  1937: Emilio Segrè + Carlo Perrier (Palermo) identified Tc in cyclotron-bombarded Mo foil
  Named "technetos" (Greek: artificial)
  All isotopes radioactive; ⁹⁹Tc is lightest element with no stable isotopes

WHY NO STABLE ISOTOPES?
  Z=43: odd proton number + odd-odd combinations unfavorable
  N=43 and N=55 both odd or odd-even → binding energy insufficient for stability
  Adjacent elements Ru (44) and Mo (42) both have many stable isotopes

MEDICAL IMAGING — ⁹⁹ᵐTc:
  99m = metastable nuclear isomer of ⁹⁹Tc
  t½ = 6 hours → adequate for scanning, decays quickly (low long-term dose)
  Decays by γ emission (140 keV) → perfect for gamma camera imaging
  ⁹⁹ᵐTc is produced from ⁹⁹Mo decay (t½ = 66 hr) in hospital generator ("cow")
  Pharmaceutical labeling: ⁹⁹ᵐTc + phosphonate (bone scans), HMPAO (brain), MAG3 (kidney)
  ~80% of all nuclear medicine procedures use ⁹⁹ᵐTc → ~40 million procedures/year globally

SUPPLY CHAIN CONCERN:
  ⁹⁹Mo made in high-flux reactors (HEU → LEU conversion ongoing)
  Major producers: NRU (Canada), HFR (Netherlands), BR2 (Belgium) — all aging reactors
  Brief 2009-2010 shortage when NRU + HFR both offline → medical imaging disrupted
  Cyclotron-produced ⁹⁹ᵐTc (bypassing ⁹⁹Mo) now available as backup
```

---

## The Platinum Group Metals (PGMs)

Ru, Rh, Pd, Os, Ir, Pt — six metals with broadly similar properties, all extremely rare.

```
RARITY (crustal abundance, ppm):
  Ru: 0.001 | Rh: 0.0002 | Pd: 0.015 | Os: 0.0005 | Ir: 0.0004 | Pt: 0.005

Compare: Au: 0.004 ppm, Ag: 0.075 ppm
PGMs come primarily from sulfide ore deposits (South Africa 75% of Pt+Pd supply)
and as byproducts of Ni/Cu refining

COMMON PROPERTIES:
  High melting points, corrosion resistant, dense, catalytically active
  Tend to concentrate together in nature (siderophilic + chalcophilic)
  Market price: Rh ~$5000-30,000/oz (most variable), Ir ~$5000/oz, Pt ~$1000/oz
```

### Palladium (Pd, Z=46) and Catalysis

```
Pd: [Kr] 4d¹⁰  (Aufbau exception: 4d full, 5s empty)

PALLADIUM-CATALYZED CROSS-COUPLING:
  The class of reactions that earned the 2010 Nobel Chemistry Prize
  (Heck, Negishi, Suzuki — three independent coupling methodologies)

  GENERAL MECHANISM (oxidative addition / transmetalation / reductive elimination):
  ┌──────────────────────────────────────────────────────────────────────┐
  │  Pd⁰ (catalyst, 14e⁻) ──oxidative addition──→ Pd²⁺-RX complex        │
  │                                                                      │
  │  Pd²⁺-RX + R'M ──transmetalation──→ Pd²⁺-R-R'  (M = B, Zn, Sn...)    │
  │                                                                      │
  │  Pd²⁺-R-R' ──reductive elimination──→ R-R' + Pd⁰ (regenerated)       │
  └──────────────────────────────────────────────────────────────────────┘

  SUZUKI COUPLING:  Ar-X + Ar'-B(OH)₂ → Ar-Ar'  (X = Br, I, OTf; Pd/base)
  HECK REACTION:    Ar-X + R-CH=CH₂ → Ar-CH=CH-R  (C–C via Pd)
  NEGISHI COUPLING: Ar-X + Ar'-ZnX → Ar-Ar'  (organozinc)
  BUCHWALD-HARTWIG: Ar-X + R₂NH → Ar-NR₂  (C–N coupling)
  WACKER OXIDATION: CH₂=CH₂ + ½O₂ → CH₃CHO  (Pd-Cu catalyst — industrial acetaldehyde)

  Impact: enables construction of C–C and C–N bonds that were previously difficult
  Used in: >40% of pharmaceutical syntheses involve at least one Pd-coupling step
  Examples: Gleevec (imatinib), Lipitor (atorvastatin), countless others

PALLADIUM HYDROGEN ABSORPTION:
  Pd absorbs up to 900× its own volume of H₂ (PdH₀.₆ at room temp)
  H atoms occupy octahedral interstices in FCC Pd lattice
  → H₂ purification: H₂ passes through Pd membrane; impurities don't
  → Hydrogen sensors: Pd thin film resistivity changes with H₂ absorption
  → Catalytic hydrogenation: Pd/C most common lab hydrogenation catalyst
```

### Platinum (Pt, Z=78) — Catalytic Converter and Cisplatin

```
AUTOMOTIVE CATALYTIC CONVERTER:
  Three-way catalyst (TWC): reduces 3 pollutants simultaneously
  Monolith: cordierite ceramic + washcoat (Al₂O₃, CeO₂, ZrO₂) + Pt + Pd + Rh

  REACTIONS:
    CO oxidation:      2CO + O₂ → 2CO₂         (Pt, Pd)
    HC oxidation:      CₓHᵧ + O₂ → CO₂ + H₂O  (Pt, Pd)
    NOₓ reduction:     2NO + 2CO → N₂ + 2CO₂   (Rh critical)

  Lambda window: operates near stoichiometric (λ=1) exhaust to enable all three reactions
  → Oxygen sensor (lambda probe) in exhaust pipe → feedback to fuel injection ECU
  One catalytic converter contains ~3-7 g Pt+Pd+Rh

CISPLATIN — CIS-[PtCl₂(NH₃)₂]:
  Discovery: Barnett Rosenberg (1965) — noticed cells near Pt electrodes stopped dividing
  Mechanism:
    Cl⁻ ligands replaced by H₂O inside cell (low Cl⁻ environment)
    → Pt binds to N7 of adjacent guanines in DNA (1,2-intrastrand crosslink most common)
    → DNA kinks 40° → blocks replication/transcription → apoptosis
  Uses: testicular cancer (90%+ cure rate, transformative), ovarian, bladder, lung
  Resistance and toxicity: nephrotoxicity, ototoxicity, peripheral neuropathy
  → Carboplatin (less nephrotoxic), oxaliplatin (colorectal, avoids cisplatin resistance)

FUEL CELL CATALYST:
  PEM fuel cell cathode: O₂ + 4H⁺ + 4e⁻ → 2H₂O (oxygen reduction reaction, ORR)
  Pt best known ORR catalyst (but slow kinetics → large electrode area needed)
  Research: Pt-Co, Pt-Ni alloys; Fe-N-C catalysts; single-atom catalysts
  → Major barrier to affordable H₂ fuel cells
```

### Rhodium (Rh, Z=45) and Iridium (Ir, Z=77)

```
RHODIUM:
  Most expensive PGM; ~3 g per car catalytic converter (critical for NOₓ reduction)
  Wilkinson's catalyst: [(Ph₃P)₃RhCl] — first homogeneous hydrogenation catalyst (1966)
    Nobel 1973 (Wilkinson); revolutionized pharmaceutical synthesis
  Rh mirror: reflective in UV → UV mirrors for spectroscopy
  Price volatility: Rh hit $29,000/oz in 2021 (supply disruption + catalytic converter demand)

IRIDIUM:
  Second-densest element: 22.56 g/cm³ (Os is densest at 22.59)
  Hardest naturally occurring element; most corrosion-resistant metal known
  Melting point: 2446°C
  Iridium anomaly (K-Pg boundary): Alvarez hypothesis (1980) — thin iridium-rich clay layer
    at Cretaceous-Paleogene boundary (66 Ma) → extraterrestrial impactor
    Iridium much more abundant in asteroids than Earth's crust → evidence for impact event
    → ~75% species extinction (dinosaurs, ammonites, etc.)
  OLEDs: Ir-based phosphorescent emitters (green, red) — critical for OLED display efficiency
    Ir enables harvesting of both singlet + triplet excitons → up to 4× more efficient than
    fluorescent emitters (phosphorescence from spin-orbit coupling — Ir's heavy atom effect)
  Spark plugs: Ir alloy electrode → high temperature + oxidation resistance; 100,000+ mile life
  Radioisotope: Ir-192 (γ source for industrial radiography, brachytherapy)
```

---

## Cadmium (Cd, Z=48) and Osmium (Os, Z=76)

```
CADMIUM (Cd, Z=48):
  [Kr] 4d¹⁰ 5s²  — Zn-like chemistry; always +2; no d-d color (d¹⁰)
  Produced as byproduct of Zn smelting (Cd and Zn always co-occur in sulfide ores)

  TOXICOLOGY — ITAI-ITAI DISEASE ("ouch-ouch"):
    1950s Toyama Prefecture, Japan: Jinzu River contaminated by Mitsui Mining Cd waste
    Cd²⁺ replaces Ca²⁺ in bone (similar ionic radius) → ostemalacia + renal tubule damage
    Simultaneous skeletal pain + renal failure; victims cried out in pain → named "itai-itai"
    ~200 confirmed deaths; landmark environmental law case in Japan
    Cd accumulates in kidney cortex (half-life ~30 yr) → chronic low-level exposure is insidious
    Main current sources: contaminated rice/wheat (cadmium fertilizer impurities), tobacco smoke

  APPLICATIONS (declining due to toxicity):
    NiCd batteries: being phased out; Cd is the cathode in Ni(OH)₂/KOH/Cd cells
    CdTe solar cells: First Solar's thin-film PV technology (~22% efficiency)
      CdTe layer: ~3 μm thick; direct bandgap 1.45 eV (nearly ideal for solar spectrum)
      LIFECYCLE NOTE: less total Cd per kWh than coal combustion (coal releases Cd as trace)
    CdSe quantum dots: size-tunable emission (QD displays, bioimaging)
      2 nm QD → blue emission; 7 nm → red (quantum confinement shifts bandgap)
      Cd-free alternatives (InP, perovskite) being developed due to RoHS regulation

OSMIUM (Os, Z=76):
  [Xe] 4f¹⁴ 5d⁶ 6s²
  DENSEST ELEMENT: 22.59 g/cm³ (just ahead of Ir at 22.56)
  Highest measured bulk modulus of any element (462 GPa)

  OsO₄ (osmium tetroxide) — electron microscopy staple:
    Os is oxidized to volatile OsO₄ (mp = 40°C, bp = 130°C)
    OsO₄ reacts with C=C double bonds and lipid membranes → deposits Os metal
    Electron-dense Os staining → high contrast in TEM (transmission electron microscopy)
    Standard protocol for biological specimen preparation (fixation → OsO₄ staining → resin → sectioning)
    HAZARD: OsO₄ vapor is extremely toxic (eye damage at ppb levels) + osmylates cornea → blindness
    → must be used in fume hood; contained secondary fixation

  ALLOYS:
    Os-Ir alloys: very hard, corrosion-resistant → fountain pen nibs, compass bearings, record stylii
    Fountain pen tip alloy (Osmiridium) defined the nib tip; modern tips use Ru-Ir instead
    (Os more expensive and harder to fabricate)

  CATALYSIS:
    Os-based catalysts for Sharpless asymmetric dihydroxylation of alkenes
    AD-mix reagents use K₂OsO₄ (catalytic) + K₃Fe(CN)₆ (reoxidant)
    → pharmaceutical synthesis; Nobel 2001 (Sharpless)
```

## Silver (Ag, Z=47) and Gold (Au, Z=79)

### Silver

```
[Kr] 4d¹⁰ 5s¹  (Aufbau exception, like Cu)
HIGHEST ELECTRICAL CONDUCTIVITY of any element (1.59 μΩ·cm vs Cu 1.68)
HIGHEST THERMAL CONDUCTIVITY of any element (429 W/m·K)
HIGHEST OPTICAL REFLECTIVITY of any metal (>95% in visible)

PHOTOGRAPHY (historical):
  AgBr (and AgCl, AgI): light-sensitive silver halides
  Exposure: hν → Ag⁺ + e⁻ → Ag⁰ (latent image — clusters of Ag atoms)
  Development: silver developer (reducing agent) amplifies Ag⁰ → visible image
  Fixing: Na₂S₂O₃ dissolves unexposed AgBr → [Ag(S₂O₃)₂]³⁻ (soluble complex)
  Film photography peaked ~1990s → digital (CCD/CMOS) replacement
  AgBr still used in X-ray film (medical, industrial), fine-art photography

ANTIMICROBIAL:
  Ag⁺ kills bacteria by: binding sulfur/nitrogen in proteins, disrupting membrane,
  generating ROS, inhibiting DNA replication
  Ag-impregnated wound dressings (Mepilex Ag), catheters, endotracheal tubes
  Colloidal Ag nanoparticles: controversial supplements; actual efficacy disputed
  AgNO₃: prophylactic eyedrops for neonatal gonorrheal ophthalmia (Credé's method, 1881)

SOLAR CELLS:
  ~10% of Ag demand comes from PV industry
  Silver paste screen-printed contacts on Si solar cells → collects current
  Each 60-cell Si panel uses ~20g Ag → supply concern as PV scales
  Research: replacing Ag contacts with Cu (harder due to Cu oxidation)
```

### Gold (Au, Z=79)

```
[Xe] 4f¹⁴ 5d¹⁰ 6s¹  (Aufbau exception + relativistic effects dominant)
NOBLE METAL: doesn't tarnish, doesn't react with O₂ or most acids
  Dissolves in: aqua regia (3:1 HCl:HNO₃), and CN⁻ solution (with O₂)
  Reason for inertness: relativistic 6s orbital stabilization → high IE + EA for Au

GOLD CHEMISTRY:
  Au(I): [Au(CN)₂]⁻ (gold cyanide, mining leach), Au₂S, AuCl
  Au(III): AuCl₄⁻ (tetrachloroaurate — dissolves in aqua regia)
  Au(−I): auride ion in Cs⁺Au⁻ — gold acting as halogen analog (relativistic effect again)

MINING:
  Cyanide leaching: 4Au + 8 NaCN + O₂ + 2H₂O → 4 Na[Au(CN)₂] + 4 NaOH
  Environmental risk: cyanide tailings ponds; CN⁻ degrades, but spills catastrophic
  Artisanal mining: Hg amalgamation (Hg + Au → amalgam → heat off Hg → recover Au)
    → massive Hg pollution in Amazon, Africa, SE Asia

ELECTRONICS:
  Au wire bonding: 25 μm Au wire bonds chip die to package leads
  Au plating on connectors: corrosion resistance → reliable low-resistance contacts
  Gold nanoparticles: surface plasmon resonance → wine-red color (Mie scattering)
    → pregnancy tests (Au-antibody conjugates aggregate → color change)
    → photothermal cancer therapy

MONETARY GOLD:
  Bretton Woods (1944–1971): USD pegged to Au ($35/oz); other currencies pegged to USD
  Nixon shock (1971): US abandons gold standard → floating exchange rates
  IMF reserves: ~2814 tonnes Au (2024); US holds ~8133 tonnes (Fort Knox + NY Fed)
  Gold as inflation hedge: no yield → carry cost; but stores value across millennia
```

---

## Mercury (Hg, Z=80) — Liquid Metal, Toxic Legacy

```
[Xe] 4f¹⁴ 5d¹⁰ 6s²  — relativistic 6s² stabilization → weakest metallic bonding → liquid at STP
mp = −38.8°C, bp = +356.7°C
Density: 13.5 g/cm³ (liquid — dense enough to support iron floating in it)

UNIQUE PHYSICAL PROPERTIES:
  Liquid at room temp (only metal, along with gallium at slightly above RT)
  Near-constant thermal expansion → thermometers (replaced in most uses)
  Low vapor pressure → seals in vacuum gauges, diffusion pumps, switches
  Does not wet glass → forms convex meniscus (unlike water) → Torricelli barometer

MERCURY COMPOUNDS:
  HgO (red/yellow): thermally decomposes → historically important (Lavoisier, Priestley 1774)
  HgCl₂ (corrosive sublimate): extremely toxic; disinfectant (historical), wood preservative
  HgCl (calomel, Hg₂Cl₂): mercurous chloride; reference electrode (SCE), laxative (historical)
  CH₃Hg⁺ (methylmercury): organomercury, MOST toxic form — biomagnifies in food chain

MINAMATA DISEASE:
  1950s Japan: Chisso chemical plant dumped HgO → fish methylated it → bioaccumulation
  Local population ate fish → CH₃Hg⁺ poisoned nervous system
  Symptoms: ataxia, tunnel vision, hearing loss, birth defects, death
  ~2000 confirmed deaths; ~10,000 severely affected; cases ongoing until 1968
  → Minamata Convention on Mercury (2013): global treaty phasing down Hg use/emissions

MERCURY ELIMINATION:
  Fluorescent lamps: Hg vapor → UV → phosphor → visible (4-5 mg Hg per bulb, being replaced by LED)
  Dental amalgam (Ag-Sn-Cu-Hg alloy): being phased out (Minamata Convention pressure)
  Chlor-alkali: mercury cell process → replaced by membrane cell (eliminating Hg)
  Thermometers/sphygmomanometers: banned in many countries (Hg spill hazard)

STILL USED:
  Certain light switches, relays (sealed — no vapor release)
  Scientific instrumentation
  Dental amalgam (ongoing transition)
  Artisanal gold mining (illicit)
```

---

**Why Hf and Zr are nearly inseparable — the lanthanide contraction:** Normally, atomic radius increases down a group as each period adds a new electron shell. Hf (Period 6) should be substantially larger than Zr (Period 5). But between Zr and Hf, the 14 lanthanide elements fill the 4f subshell — and f electrons are poor at shielding nuclear charge. The 14 additional protons added across the lanthanides pull the electron cloud inward without proportional shielding, so the expected radius increase is nearly canceled. Result: Zr radius = 160 pm; Hf radius = 159 pm — essentially identical. Identical radius → identical chemistry → they occur together in every ore and cannot be separated by classical crystallization or precipitation. Separation requires solvent extraction (tributyl phosphate in HNO₃) or ion exchange — the same techniques used for separating adjacent lanthanides from each other. See 10-LANTHANIDES.md for the full lanthanide contraction mechanism.

## Hafnium (Hf, Z=72) and Tantalum (Ta, Z=73)

```
HAFNIUM:
  [Xe] 4f¹⁴ 5d² 6s²  — nearly identical radius to Zr (lanthanide contraction effect)
  Hardest to separate from Zr (all Zr ores contain Hf; usually 0.5-2%)
  Used in nuclear: Hf ABSORBS neutrons strongly (opposite of Zr which is transparent)
  → Hf control rods in submarine reactors (Naval Reactors, US Navy)
  → Must be removed from Zr used in reactor fuel cladding

  HfO₂ — HIGH-k GATE DIELECTRIC:
  Intel 45nm node (2007): replaced SiO₂ gate oxide with HfO₂
  Higher dielectric constant (k~25 vs SiO₂ k~3.9) → same capacitance with thicker film
  → Reduced quantum mechanical tunneling leakage → lower power consumption
  → This was the biggest change to MOSFET structure in 40 years

TANTALUM:
  [Xe] 4f¹⁴ 5d³ 6s²  — corrosion resistant in almost everything (even HF) due to Ta₂O₅
  CAPACITORS: Ta₂O₅ dielectric → high capacitance per volume
    Tantalum capacitors in virtually every mobile device, hearing aid, medical implant
    ~60% of world's Ta → capacitors
    Source: ~40% from DRC (coltan = columbite-tantalite ore) — conflict mineral concerns
  MEDICAL: Ta mesh for hernia repair; Ta markers (radio-opaque); Ta for cranioplasty (Ti now mostly)
  CORROSION RESISTANT EQUIPMENT: heat exchangers, column internals in chemical plants
```

---

## Yttrium (Y, Z=39)

```
[Kr] 4d¹ 5s²  — always +3; classified as rare earth alongside lanthanides (similar radius, chemistry)

YAG (yttrium aluminum garnet, Y₃Al₅O₁₂):
  Nd:YAG laser: Nd³⁺ doped in YAG host crystal → 1064 nm fundamental, 532 nm (frequency doubled)
    Industrial cutting, welding, marking; ophthalmic surgery (capsulotomy); LIDAR
  Er:YAG laser: 2940 nm → absorbed strongly by water/hydroxyapatite → dental drilling, skin resurfacing
  Ho:YAG laser: 2100 nm → urological surgery, orthopedics

Y₂O₃ (yttria):
  Stabilizes ZrO₂ (see Zr section below)
  High-purity Y₂O₃ → phosphors, optical glass
  YBa₂Cu₃O₇ (YBCO): high-temperature superconductor (Tc = 93 K, above liquid N₂ boiling point)
    → Second-generation HTS wire for MRI, wind turbine generators, superconducting motors
```

## Zirconium (Zr, Z=40)

```
[Kr] 4d² 5s²  — nearly always +4; low neutron capture cross-section (0.18 barns)

NUCLEAR:
  Zircaloy-2, Zircaloy-4: Zr alloys used as PWR/BWR fuel rod cladding
    Transparent to neutrons → doesn't waste neutron economy
    Corrosion-resistant in high-temperature water (ZrO₂ passivation)
    Must be Hf-free (Hf σ_n = 100 barns) → most expensive purification step
    Fukushima note: at 1200°C Zr reacts with steam → ZrO₂ + H₂ (explosion source)

ZrO₂ (zirconia ceramics):
  Monoclinic (low T) → tetragonal (1170°C) → cubic (2370°C): phase transitions cause cracking
  YSZ (yttria-stabilized zirconia): Y³⁺ substitutes Zr⁴⁺ → stabilizes cubic/tetragonal phase
    Thermal barrier coatings (TBC): 100–300 μm YSZ on Ni superalloy turbine blades
      Thermal conductivity 2.2 W/m·K (vs Ni alloy 12 W/m·K) → blades survive 1500°C gas
    Solid oxide fuel cell (SOFC) electrolyte: O²⁻ conductor at 700–1000°C
  3Y-TZP (tetragonal zirconia): transformation-toughened; fracture toughness rivals steel
    Dental crowns, kitchen knives, bearing balls, smartphone back panels (Xiaomi)
```

## Niobium (Nb, Z=41)

```
[Kr] 4d⁴ 5s¹  (Aufbau exception — half-filled d shell more stable)
Soft metal, corrosion resistant, superconducting below 9.25 K

SUPERCONDUCTORS:
  NbTi (niobium-titanium): Tc = 9.2 K, Hc2 (4.2 K) = 15 T
    Most widely deployed commercial superconductor by mass
    All large-bore MRI magnets (1.5 T, 3 T) use NbTi wire
    LHC dipole magnets: NbTi at 1.9 K → 8.33 T field
  Nb₃Sn (niobium-tin): Tc = 18 K, Hc2 = 30 T
    Higher field capability → next-generation MRI (7 T+), ITER toroidal field coils
    More brittle → must wind coils before reacting; complex manufacturing

STEEL:
  HSLA (high-strength low-alloy): 0.03–0.05% Nb by mass
    Grain refining + precipitation hardening → ~50% higher yield strength vs plain carbon
    → Structural steel (bridges, pipelines, offshore platforms, auto body panels)
    → ~70% of Nb production goes into steel; Brazil (Araxá CBMM mine) supplies ~80% globally

CAPACITORS AND ELECTRONICS:
  NbO (niobium monoxide): competitor to Ta capacitors
    Similar performance at lower cost; emerging in some mobile device applications
```

## Ruthenium (Ru, Z=44)

```
[Kr] 4d⁷ 5s¹  — Pt group metal; hardest and most volatile of the group

CATALYSIS:
  Grubbs catalyst (Ru-carbene complex): olefin metathesis → Nobel 2005 (Grubbs, Schrock, Chauvin)
    C=C bond scrambling: R₁CH=CHR₁ + R₂CH=CHR₂ ⇌ 2 R₁CH=CHR₂
    Ring-closing metathesis: key tool in natural product synthesis and drug manufacturing
    1st gen (PCy₃)₂Cl₂Ru=CHPh; 2nd gen (Hoveyda-Grubbs): more stable, recyclable
  Ammonia synthesis (emerging): Ru-based catalysts operate at lower T/P than Fe (Haber-Bosch)
    → "Green Haber-Bosch" using renewable electricity at lower temperatures

ELECTRONICS:
  Ru hard disk overcoat: thin Ru layer between magnetic recording layer and CoCrPt grains
    → Antiferromagnetic coupling layer in perpendicular recording media
  Ru electrodes in DRAM capacitors (replacing Ti/TaN in advanced nodes)

RuO₂:
  Dimensionally stable anode (DSA) in chlor-alkali electrolyzers → >70 million tonnes Cl₂/yr

PHOTOSENSITIZER:
  Ru(bpy)₃²⁺: metal-to-ligand charge transfer (MLCT) absorption at 452 nm
    Excited state → reductant or oxidant depending on quencher
    → Artificial photosynthesis research, ECL (electrochemiluminescence) immunoassays (Roche)
    → Photoredox catalysis (organic synthesis, MacMillan group)
```

---

## Decision Cheat Sheet

| Application | Metal | Key chemistry |
|-------------|-------|---------------|
| Pharmaceutical cross-coupling | Pd | Suzuki, Heck, Negishi, Buchwald-Hartwig |
| Catalytic converter (NOₓ) | Rh | NOₓ reduction requires Rh specifically |
| Catalytic converter (CO/HC) | Pt, Pd | Oxidation catalysts |
| Cancer chemotherapy | Pt | Cisplatin, carboplatin, oxaliplatin |
| Semiconductor gate dielectric | Hf | HfO₂ high-k (Intel 45nm+) |
| Nuclear fuel cladding | Zr | Low neutron cross-section (Hf removed) |
| MRI superconducting magnet | Nb (NbTi or Nb₃Sn) | Tc = 9-18 K, critical field 15-30 T |
| OLED phosphorescent emitter | Ir | Heavy atom spin-orbit → phosphorescence |
| Electronics wire bonds/contacts | Au | Corrosion resistance, reliability |
| Industrial cutting tools | W (WC + Co) | Hardness near diamond, high T stable |
| H₂ purification membrane | Pd | Selective H₂ absorption/permeation |

---

## Common Confusion Points

**"Why does Pd/C work as a catalyst but Pd in solution doesn't?"**
Heterogeneous Pd/C: Pd nanoparticles on activated carbon → surface Pd atoms act as active sites
for H₂ dissociation and alkene adsorption. In solution, Pd⁰ as a lone metal is not stable.
Homogeneous Pd: ligand-stabilized Pd⁰ complexes (like Pd(PPh₃)₄) are the active cross-coupling
catalysts — they operate by the OA/TM/RE mechanism and are soluble. Different applications.

**"Why is the K-Pg iridium anomaly evidence for an asteroid, not a volcano?"**
Volcanic eruptions can release Ir, but the K-Pg layer is globally synchronous (same age everywhere)
and the Ir concentration matches chondritic (stony meteorite) composition. Volcanic Ir would be
local and have different isotope ratios. Plus: the impact crater was found (Chicxulub, 1991).

**"Mercury is liquid — can I touch it?"**
A brief skin contact with liquid Hg is not acutely dangerous (low dermal absorption of elemental
Hg). The danger is: (1) Hg vapor inhalation (elemental Hg is volatile at RT — don't heat it, don't
work with it in enclosed spaces), (2) methylmercury formation in environment, (3) chronic low-level
exposure accumulates (Hg half-life in brain is years). The old "roll it around in your hand" demos
in schools were concerning primarily for vapor exposure.
