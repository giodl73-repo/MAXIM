---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/oceanography/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/oceanography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:oceanography:overview
kind: guide
module: oceanography
section: oceanography
title: Oceanography - Field Overview
status: source-custody
source_custody: partial
current_path: oceanography/00-OVERVIEW.md
canonical_path: oceanography/00-OVERVIEW.md
backsource_ids: [proof-backfill:oceanography:00-overview, git-history:oceanography:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Oceanography — Field Overview

## The Big Picture

Wind, density differences, and tides can all drive ocean currents. Which mechanism dominates depends on the location and type of current [@noaaOceanCurrent].

```
+==============================================================================+
|                        EARTH'S OCEAN SYSTEM                                  |
|               71% of planetary surface — 97% of all liquid water             |
+==============================================================================+
|                                                                              |
|   PHYSICAL          CHEMICAL          GEOLOGICAL         BIOLOGICAL          |
|   OCEANOGRAPHY      OCEANOGRAPHY      OCEANOGRAPHY       OCEANOGRAPHY        |
|   ───────────       ────────────      ────────────       ────────────        |
|   Heat transport    Seawater chem     Seafloor morph     Marine ecology      |
|   Currents/gyres    Carbonate system  Plate tectonics    Food webs           |
|   Stratification    Nutrient cycles   Sediment records   Microbial loops     |
|   Waves/tides       Trace metals      Hydrothermal       Deep sea biology    |
|   Sound channels    Ocean acidif.     vents/seeps        Fisheries science   |
+==============================================================================+
|                                                                              |
|   OCEAN BASINS (5)                          DEPTH PROVINCES                  |
|   ─────────────                             ────────────────                 |
|   Pacific  165M km²  deepest mean          Epipelagic     0–200 m            |
|   Atlantic  82M km²  saltiest              Mesopelagic    200–1,000 m        |
|   Indian    73M km²  warmest mean          Bathypelagic   1,000–4,000 m      |
|   Southern  21M km²  stormiest             Abyssopelagic  4,000–6,000 m      |
|   Arctic    14M km²  shallowest mean       Hadalpelagic   6,000–11,000 m     |
|                                                                              |
+==============================================================================+
|  Global mean depth: 3,688 m     Max depth: 10,935 m (Challenger Deep)       |
|  Volume: 1.335 billion km³      Mean salinity: ~35 PSU                       |
|  Thermohaline residence time: ~1,000–2,000 yr                                |
+==============================================================================+
```

---

## Ocean Basin Structure

```
  SHELF       SLOPE         RISE        ABYSSAL PLAIN     MID-OCEAN RIDGE
 0─200 m    200─2000 m   2000─4000 m    4000─6000 m       varies
┌──────────┐
│Continental│\
│  Crust   │  \                                         /──────────────\
│ (~35 km) │    \───────────────────────────────────────  Ridge Crest  │
└──────────┘     Submarine canyons cut the slope         Rift Valley  │
                  Turbidite flows carry sediment down                   └──

MORPHOLOGICAL FEATURES:
  Continental shelf    <200 m, <0.1° slope — geologically part of continent
  Continental slope    200–2000 m, 1–4° slope, cut by submarine canyons
  Continental rise     sediment apron at base of slope (turbidite lobes)
  Abyssal plain        flattest terrain on Earth, 4–6 km depth
  Mid-ocean ridge      60,000 km global chain, seafloor spreading center
  Trench               subduction margins, deepest zones up to 11 km
  Seamount             isolated volcanic peak >1000 m above seafloor
  Guyot                flat-topped seamount (wave-planed when at surface)
  Fracture zone        transform fault scar offsetting ridge segments
```

---

## Ocean Provinces by Depth and Light

```
SURFACE ─────── 0 m
   EPIPELAGIC (sunlit zone)        0–200 m    Photosynthesis possible
─────────────── ~200 m
   MESOPELAGIC (twilight zone)     200–1000 m  Dim light; vertical migration
─────────────── 1000 m
   BATHYPELAGIC (midnight zone)    1–4 km      No light; permanent darkness
─────────────── 4000 m
   ABYSSOPELAGIC                   4–6 km      Near-freezing; high pressure
─────────────── 6000 m
   HADALPELAGIC (hadal zone)       >6 km       Only in trenches
─────────────── 10,935 m CHALLENGER DEEP

BENTHIC ZONES (seafloor equivalents):
  Sublittoral     shelf seafloor
  Bathyal         slope seafloor
  Abyssal         abyssal plain seafloor
  Hadal           trench floor
```

---

## Field Branches

| Branch | Core Problems | Key Methods |
|--------|--------------|-------------|
| Physical oceanography | Heat/momentum transport, circulation, waves | CTD casts, ADCP, Argo floats, satellite altimetry |
| Chemical oceanography | Seawater composition, biogeochemical cycles | Water column sampling, isotope analysis, mass spec |
| Geological oceanography | Seafloor structure, sediment records, tectonics | Seismic surveys, sediment cores, multibeam sonar |
| Biological oceanography | Marine food webs, productivity, biodiversity | Net tows, acoustic backscatter, eDNA, flow cytometry |
| Ocean-atmosphere coupling | Heat/gas exchange, El Niño, monsoon dynamics | Reanalysis products, buoy arrays, flux towers |
| Paleoceanography | Past ocean states, climate reconstructions | Foram isotopes (δ18O, δ13C), biomarkers, sediment cores |
| Operational oceanography | Navigation, fisheries, offshore engineering | Real-time sensor networks, NWP/ocean model ensembles |

---

## Measurement History

```
PRE-INSTRUMENTAL
  ~1850   Matthew Fontaine Maury — first wind/current charts from ship logs
  1872–76 HMS Challenger — first systematic deep-ocean survey
           550 new species, bathymetric soundings, water chemistry

INSTRUMENTAL
  1925–27 RV Meteor — echo sounding, systematic Atlantic bathymetry
  1950s   Project MOHOLE — first deep ocean drilling proposal/execution
  1957–58 International Geophysical Year — global ocean cooperation
  1960    Bathyscaphe Trieste reaches Challenger Deep (10,916 m)
  1960s   GEOSECS — global geochemical survey of ocean water masses

SATELLITE ERA
  1978    Seasat — first ocean altimetry (3 months only, then failure)
  1985    NOAA AVHRR sea-surface temperature mapping
  1992    TOPEX/Poseidon — precise SSH, confirmed El Niño monitoring
  1999    Jason-1 through Jason-3 continuity of altimetry record

MODERN OBSERVING SYSTEMS
  2000    Argo float program (2000 floats by 2007, 4000+ by 2012)
  2006    Deep-sea observatories: OOI, NEPTUNE Canada, EMSO
  2010s   AUVs, ocean gliders, undulating tow vehicles
  2016    Deep Argo: profiles to 6000 m
  2020s   BioArgo (BGC-Argo): add O2, chl, NO3, pH, irradiance
```

---

## Physical Constants and Key Scales

| Quantity | Value | Notes |
|----------|-------|-------|
| Mean salinity | 35 PSU | Practical Salinity Unit (g/kg × 1000) |
| Seawater density | 1025–1028 kg/m³ | ~3% denser than freshwater |
| Specific heat capacity | 3,990 J/(kg·K) | Oceans store ~1000× more heat per kg than air |
| Freezing point (35 PSU) | −1.8°C | Depressed by dissolved salts |
| Speed of sound | ~1480–1520 m/s | Temperature and pressure dependent |
| SOFAR channel depth | ~800–1200 m | Sound minimum velocity axis |
| Thermocline depth (tropics) | 50–200 m | Absent at high latitudes |
| Tidal period (M2) | 12.42 hr | Dominant semi-diurnal constituent |
| Baroclinic Rossby radius | 10–100 km | Mesoscale eddy length scale |
| Thermohaline overturn | ~1000 yr | Deep water ventilation timescale |

---

## How the Subdirectories Connect

```
01-OCEAN-PHYSICS ────── Density / T-S structure / stratification / sound
         │
         ├──► 02-THERMOHALINE ── AMOC / deep water formation / overturning
         │
         ├──► 03-WAVES-TIDES ── surface waves / internal waves / tidal forcing
         │
         └──► 04-OCEAN-CURRENTS ── gyres / geostrophic / Ekman / upwelling

05-MARINE-GEOLOGY ───── Seafloor morphology / ridges / trenches / sediments
         │
         └──► 06-DEEP-SEA ──── Hadal / hydrothermal vents / cold seeps

07-OCEAN-CHEMISTRY ──── Seawater ions / carbonate buffer / acidification / OMZ

08-MARINE-BIOLOGY ───── Plankton / trophic pyramid / coral / cetaceans / DSL

09-COASTAL-SYSTEMS ──── Estuaries / deltas / barrier islands / erosion

10-SEA-LEVEL-CLIMATE ── Isostasy / eustasy / IPCC projections / storm surge

11-OCEAN-EXPLORATION ── Instruments / submersibles / Argo / observing systems
```

---

## Computational and Engineering Bridges

The ocean is a geophysical fluid dynamics problem on a rotating sphere. If you know Navier-Stokes, the governing equations are the same — plus salinity as a second scalar, plus buoyancy-driven convection from thermohaline forcing. Geostrophic balance (Coriolis ≈ pressure gradient) is the large-scale force balance, analogous to the hydrostatic approximation in atmospheric dynamics. Stratification is simply a stable density gradient resisting vertical mixing — the same stability analysis as in control theory (Brunt-Väisälä frequency is the natural frequency of the linearized perturbation).

Signal processing maps directly: sonar is active acoustic sensing (matched filtering, Doppler processing for current velocity via ADCP), the SOFAR channel is a waveguide (acoustic normal modes), and ocean noise spectra are analyzed with the same FFT/spectral estimation tools as any engineering signal. Thermodynamics drives stratification: the T-S diagram is a phase diagram for seawater, with density as the state variable. Heat transport is solved as a diffusion-advection PDE. The thermohaline circulation is buoyancy-driven convection at planetary scale — the same physics as a convective heat exchanger, but the fluid is saltwater and the domain is the global ocean basin.

## Cross-Library Connections

| Topic | Covered elsewhere |
|-------|-------------------|
| Thermohaline / AMOC climate feedbacks | natural-sciences/14-ATMOSPHERE-CLIMATE.md |
| Carbonate equilibrium chemistry | natural-sciences/05-ELECTROCHEMISTRY.md |
| Tidal forcing — celestial mechanics | astronomy/03-CELESTIAL-MECHANICS.md |
| Plate tectonics / seafloor spreading | natural-sciences/13-GEOPHYSICS.md |
| Fluid dynamics / rotating frames / Coriolis | mathematics/ (vector calculus, PDEs) |
| Hydrothermal vent chemistry | natural-sciences/01-ATOMIC-QUANTUM.md |
| Marine sediment paleoclimate records | paleontology/10-PALEOCLIMATOLOGY.md |
| Ocean energy / offshore structures | structural/, mechanical/ |
| Coastal engineering | structural/, construction-materials/ |

---

## Decision Cheat Sheet

| You want to understand... | Go to |
|---------------------------|-------|
| T-S diagrams, pycnocline, SOFAR channel, sound propagation | 01-OCEAN-PHYSICS |
| How AMOC works, North Atlantic deep water, thermohaline conveyor | 02-THERMOHALINE-CIRCULATION |
| Surface waves, internal waves, tsunamis, tides, amphidromic points | 03-WAVES-TIDES |
| Gulf Stream, gyres, Ekman spiral, coastal upwelling | 04-OCEAN-CURRENTS |
| Mid-ocean ridges, trenches, abyssal plains, turbidites | 05-MARINE-GEOLOGY |
| Hydrothermal vents, chemosynthesis, hadal biology | 06-DEEP-SEA |
| Seawater ion budget, carbonate buffering, ocean acidification | 07-OCEAN-CHEMISTRY |
| Phytoplankton, food webs, coral reefs, deep scattering layer | 08-MARINE-BIOLOGY |
| Estuaries, river deltas, barrier islands, mangroves | 09-COASTAL-SYSTEMS |
| Sea level rise, ice sheet contribution, storm surge | 10-SEA-LEVEL-CLIMATE |
| Argo floats, ROVs, multibeam sonar, observing networks | 11-OCEAN-EXPLORATION |

---

## Common Confusion Points

**Ocean vs. sea**: Seas are smaller, partially enclosed by land (Mediterranean, South China Sea). The five oceans are open bodies. The distinction matters legally (UNCLOS exclusive economic zones) and oceanographically (limited exchange affects salinity and circulation).

**Salinity units — PSU vs. ppt vs. g/kg**: PSU (Practical Salinity Unit) is dimensionally unitless — it's a ratio derived from conductivity. Writing "35 PSU" is conventional. Modern practice sometimes writes just "35" or uses the Absolute Salinity scale in g/kg (TEOS-10). Don't confuse with ppm (mg/kg): 35 PSU ≈ 35,000 ppm.

**In situ temperature vs. potential temperature**: In situ temperature increases adiabatically under pressure as you go deeper. Potential temperature (θ) corrects for adiabatic compression — it's the temperature a water parcel would have if raised to the surface without heat exchange. Always use θ for water mass identification and T-S diagrams.

**Epipelagic ≠ photic zone exactly**: The photic (euphotic) zone is defined optically (~1% of surface irradiance penetrating). In clear open ocean water this extends to ~200 m, matching the epipelagic boundary. But in turbid coastal water it may be only 20 m. Same depth cutoff, different physical definitions.

**Pacific vs. Atlantic deep water formation**: The North Pacific has NO equivalent of NADW formation. The Pacific is wider, receives more precipitation relative to evaporation (lower salinity), and the sill geometry differs. Deep water forms primarily in the North Atlantic and around Antarctica (AABW). The North Pacific is a water mass "dead end" — it ages and accumulates nutrient load without being refreshed from above.

**Upwelling productivity paradox**: The most productive ocean regions (eastern boundary upwelling systems — California, Benguela, Peru-Humboldt, Canary, Somalia) are found adjacent to deserts, not tropical forests. Cold, nutrient-rich water from depth supports massive phytoplankton blooms and anchovy-sardine-tuna food chains.

See also [Estuarine Sediment Cores](ESTUARINE-SEDIMENT-CORES.md).

See also [El Niño and the Southern Oscillation](12-EL-NINO-AND-SOUTHERN-OSCILLATION.md).

See also [Measuring relative sea-level change](MEASURING-RELATIVE-SEA-LEVEL-CHANGE.md).
