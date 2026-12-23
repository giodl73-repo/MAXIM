---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 06-EARTHQUAKES-VOLCANOES.md or promote .proof/backfill/sources/geology/proof-source/06-EARTHQUAKES-VOLCANOES.source.md after review"
proof_original: "06-EARTHQUAKES-VOLCANOES.md"
proof_repair_command: "proof backfill 06-EARTHQUAKES-VOLCANOES.md --output-source .proof/backfill/sources/geology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:geology:earthquakes-volcanoes
kind: guide
module: geology
section: geology
title: Earthquakes and Volcanoes - Seismic Waves, Mw Scale, Eruption Types
status: source-custody
source_custody: partial
current_path: geology/06-EARTHQUAKES-VOLCANOES.md
canonical_path: geology/06-EARTHQUAKES-VOLCANOES.md
backsource_ids: [proof-backfill:geology:06-earthquakes-volcanoes, git-history:geology:06-earthquakes-volcanoes]
concepts: [earthquakes, volcanoes]
root_concepts: [earthquakes, volcanoes]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Earthquakes and Volcanoes — Seismic Waves, Mw Scale, Eruption Types

**Bridge — elastic rebound as accumulated technical debt with a brittle failure mode:** Elastic rebound theory (Reid, 1910) is the geological version of accumulated technical debt releasing catastrophically. Tectonic plates move continuously at 2–10 cm/yr; where they are locked at fault interfaces, elastic strain accumulates silently in the surrounding rock — measurable via GPS surface deformation but invisible to casual observation. This is identical to debt accumulation: the system appears stable while stress builds. When shear stress exceeds static friction (the "debt ceiling"), rupture propagates along the fault plane at ~3 km/s — a cascading failure that releases in seconds what took centuries to accumulate. The Cascadia Subduction Zone has been locked since 1700, accumulating strain for 325+ years toward a plausible M8.7–9.2 event, but recurrence intervals are probabilistic rather than clock deadlines. Unlike software debt, there is no controlled incremental paydown option for a locked megathrust — only partial ruptures, slow slip, or a full release. The magnitude scales with the fault area ruptured and average slip, making earthquake size the integral of accumulated deficit.

## The Big Picture

Earthquakes and volcanoes are surface expressions of tectonic processes. Earthquakes release stored elastic strain; volcanoes release heat/volatile energy from depth. Both are most concentrated at plate boundaries, but both occur intraplate as well.

```
+---------------------------------------------------------------+
|        EARTHQUAKE + VOLCANO GLOBAL DISTRIBUTION               |
|                                                               |
|  SUBDUCTION ZONES (Ring of Fire):                             |
|    - Greatest earthquake hazard (megathrust M9+)              |
|    - Explosive arc volcanoes (andesite/dacite/rhyolite)       |
|    - Deep Wadati-Benioff seismicity to 700 km                 |
|                                                               |
|  DIVERGENT MARGINS (Mid-ocean ridges):                        |
|    - Shallow (< 30 km) earthquakes, M ≤ 7                     |
|    - Effusive basaltic eruptions                              |
|                                                               |
|  TRANSFORM FAULTS:                                            |
|    - Shallow seismicity, can be large (M7–8)                  |
|    - No associated volcanism                                  |
|                                                               |
|  INTRAPLATE:                                                  |
|    - Less frequent, but large events possible                 |
|    - New Madrid Seismic Zone, Yellowstone caldera             |
+---------------------------------------------------------------+
```

---

## Earthquake Mechanics — Elastic Rebound and Fault Types

**Elastic rebound theory** (Reid, 1910): rocks accumulate elastic strain as plates move. When stress exceeds rock strength (or friction), rapid slip occurs → stored strain released as seismic waves.

```
FAULT TYPES:
                        NORMAL FAULT        REVERSE FAULT       STRIKE-SLIP
                        (extension)         (compression)       (lateral)

    Hanging wall        ↙ HW down           ↗ HW up             HW and FW
    (HW) over                                                    move sideways
    footwall (FW)       |  /|               |\ |                | |
                        | / |               | \|                | |
                        |/  |               |  \                | |

    SETTING:            Rifts, normal       Subduction,         Transform
                        faults in           collision zones     faults
                        Basin & Range       (thrust faults)     (San Andreas)

    FOCAL               Tension (T)         Compression (P)     Strike-slip
    MECHANISM:          axis vertical       axis horizontal      (P and T both
                                                                  horizontal)
```

**Blind thrust faults** — no surface expression; responsible for some damaging surprises (Northridge 1994, M6.7).

---

## Seismic Waves — Propagating Through Earth

```
WAVE TYPE    MOTION              SPEED        TRAVELS THROUGH   USED FOR
-----------  ------------------  -----------  ----------------  --------
P-wave       Compressional       6–14 km/s    Solid + liquid    First arrival;
(Primary)    (push-pull,         (varies by   (travels through  Earth imaging
             longitudinal)        material)    outer core)

S-wave       Shear               3.5–8 km/s   SOLID ONLY        Shadow zone
(Secondary)  (side-to-side,                   (does NOT travel  reveals liquid
             transverse)                       through outer     outer core
                                               core)

Love wave    Horizontal shear    ~3–4.5 km/s  Surface only      Damage, fault
(surface)    (side-to-side       (slower than  (ground motion)   mapping
             along surface)       body waves)

Rayleigh     Elliptical          ~3 km/s      Surface only      Damage
wave         rolling motion                   (ground motion)    (rolling feel)
(surface)
```

**Shadow zones** — S-waves cannot travel through the liquid outer core → S-wave shadow zone starts at ~105° from epicenter. P-waves refract at CMB → P-wave shadow zone from ~105°–140°. These shadow zones confirmed the liquid outer core (1906, Oldham; 1914, Gutenberg).

**Travel time curves** — Seismographs worldwide record P and S arrivals. Difference in arrival times = distance to epicenter. Three stations minimum to locate earthquake (trilateration).

---

## Earthquake Magnitude Scales

Magnitude estimates the size of an earthquake at its source. Shaking intensity describes its effects at a location and can vary across the affected area [@usgsMagnitudeIntensity].

```
SCALE           WHAT IT MEASURES         RANGE    NOTES
--------------  -----------------------  -------  -------------------------
Richter (ML)    Local magnitude:         0–10     Original scale; surface
                log of amplitude at       (rarely  waves at specific distance
                100 km, short period      used     Only reliable M<6,
                seismograph              today)   <600 km

Surface Wave    Amplitude of 20-sec      Ms       Better for distant large
Magnitude (Ms)  surface waves                     earthquakes

Body Wave        Amplitude of P waves    Mb       Better for deep earthquakes
Magnitude (Mb)                                    (surface waves attenuated)

Moment          Seismic moment:          Mw       CURRENT STANDARD
Magnitude (Mw)  M₀ = μ × A × D          0–?      No upper limit theoretically
                (shear modulus ×          (9.5     Correctly captures very
                rupture area ×           max      large earthquake size
                average slip)            observed: on a logarithmic scale
                                         Chile
                                         1960)
```

**Intensity vs Magnitude** — Magnitude is intrinsic to the earthquake source. Intensity (Modified Mercalli, MMI I–XII) describes shaking at a specific location. Same earthquake → different MMI at different distances/ground conditions.

---

## Earthquake Hazard — Cascadia Subduction

```
CASCADIA SUBDUCTION ZONE (Pacific Northwest):
Juan de Fuca Plate subducting under N. America

Locked zone: ~100 km wide, ~20 km depth
Accumulating strain since last megathrust in 1700 (M9.0)

Last event: January 26, 1700 (dated by Japanese tsunami records
             + drowned coastal forests)

Recurrence interval: ~200–500 years
Next event: not "overdue" like a schedule; probability rises with
            accumulated strain and recurrence evidence

Expected: M8.7–9.2
Impact: Pacific Northwest coast devastation + Pacific-wide tsunami
        Seattle/Portland shaking duration: 3–5 minutes
```

---

## Volcanoes — Types and Architecture

```
SHIELD VOLCANO               STRATOVOLCANO          CINDER CONE
(basaltic/effusive)          (andesitic/explosive)  (monogenetic)

    ___                         /\                     /\
   /   \                       /  \                   /  \
  /     \                     /    \                 /    \
 /       \                   /   _  \               /      \
/         \                 /  _/ \_ \             /________\
<-- broad -->               <- steep ->           <- small ->
(Hawaii)                    (Rainier, Fuji)       (Paricutin)

CALDERA VOLCANO
Large collapse after magma chamber evacuation
(Yellowstone, Crater Lake/Mazama, Campi Flegrei)
```

| Volcano Type | Magma | Size | Eruption Style | Hazards |
|-------------|-------|------|----------------|---------|
| Shield | Basaltic | Large, gentle slope | Effusive flows | Lava flows |
| Stratovolcano | Andesitic-Dacitic | Steep, conical | Explosive + effusive | Pyroclastic flows, lahars, tephra |
| Cinder cone | Basaltic | Small, steep | Strombolian | Minimal |
| Caldera | Rhyolitic | Collapsed basin | Super-explosive | Global climate |
| Submarine | Basaltic | — | Effusive | Tsunamis if collapse |
| Maar | Any (phreatomagmatic) | Low-rimmed crater | Steam explosion | Sudden, no warning |

---

## Volcanic Explosivity Index (VEI)

Logarithmic scale 0–8 based on ejecta volume:

```
VEI   VOLUME          PLUME HEIGHT   EXAMPLE               RECURRENCE
---   --------------  -------------  --------------------   -----------
0     < 10⁴ m³        < 100 m        Mauna Loa (effusive)  Continuous
1     10⁴–10⁶ m³      100–1000 m     Stromboli             Daily
2     10⁶–10⁷ m³      1–5 km         Galeras 1993          Weekly
3     10⁷–10⁸ m³      3–15 km        Ruapehu 1945          Yearly
4     10⁸–10⁹ m³      10–25 km       Eyjafjallajökull 2010 Decades
5     10⁹–10¹⁰ m³     20–35 km       Mt. St. Helens 1980   Centuries
6     10¹⁰–10¹¹ m³    30–40 km       Pinatubo 1991         ~100 yrs
7     10¹¹–10¹² m³    > 40 km        Tambora 1815          ~1000 yrs
8     > 10¹² m³        > 40 km        Yellowstone ~640 ka   ~100,000 yrs
```

**Tambora 1815 (VEI 7):** 70,000+ direct deaths; 1816 "Year Without a Summer" (frost in July in New England); global famine.
**Pinatubo 1991 (VEI 6):** Aerosols cooled Earth ~0.5°C for ~1 year.

---

## Volcanic Hazards

```
HAZARD          DESCRIPTION                 SPEED          RANGE
--------------  --------------------------  ------------   --------
Lava flows      Molten rock                 Slow–fast      km (basalt)
                                            (1 m/hr–       Local
                                             10 km/hr)

Pyroclastic     Hot gas + ash mixture       100–700 km/h   Tens of km
flows           (density current); ≥800°C   Kills          Kills everything

Pyroclastic     Dilute, hot ash surge       Fast           Wide area
surges          (laterally focused)

Lahars          Volcanic mudflows           20–70 km/h     100s km along
                (water + ash/debris)        (rain-triggered) river valleys

Tephra/Ash      Particle fall              Varies         Hundreds to
                                                           1000s km (fine)
                                                           (Eyjafjallajökull
                                                           closed EU airspace)

Volcanic gas    SO₂, CO₂, HF, HCl          N/A            Local to global
                (Lake Nyos 1986:                           (CO₂ suffocation)
                 CO₂ density current)

Volcanic        Rapid edifice failure       Tsunamigenic   Regional
tsunamis
```

---

## Decision Cheat Sheet

| Hazard / Interpretation Question | Use This Diagnostic | Likely Interpretation |
|---|---|---|
| What fault setting is this? | Depth + focal mechanism + plate boundary | Shallow strike-slip = transform; deep events = subducting slab; thrust at trench = megathrust |
| How big can the earthquake get? | Rupture area + average slip + fault coupling | Moment magnitude scales with fault geometry, not felt shaking at one city |
| Why did one town shake worse? | Intensity, distance, basin fill, building stock | Magnitude is source size; damage is local ground motion plus exposure |
| Is a tsunami plausible? | Shallow offshore thrust + vertical seafloor displacement | Strike-slip earthquakes usually make weak tsunamis unless landslides occur |
| Is volcanic unrest magmatic? | Swarms, deformation, gas chemistry, LP tremor | One signal is ambiguous; converging seismic/geodetic/gas evidence is stronger |
| What eruption style is likely? | Magma composition + volatile content + viscosity | Basalt tends effusive; water-rich andesite/rhyolite tends explosive |
| Which volcanic hazard dominates? | Volcano type + topography + snow/ice/water | Stratovolcano valleys amplify lahars; calderas and domes threaten pyroclastic flows |
| Will ash affect climate or aviation? | VEI + plume height + SO2 injection | Stratospheric aerosols cool climate; fine ash disrupts engines and air routes |
| Is Cascadia "due"? | Paleoseismic recurrence + coupling + elapsed time | Elevated long-term hazard, not a deterministic appointment |

---

## Cross-References

- [Plate Tectonics](05-PLATE-TECTONICS.md) supplies the boundary settings behind most earthquakes and volcanoes.
- [Igneous Rocks](02-IGNEOUS-ROCKS.md) explains magma composition, differentiation, and eruption products.
- [Surficial Geology](09-SURFICIAL-GEOLOGY.md) connects hazards to landslides, lahars, and surface response.

## Common Confusion Points

**Local and moment magnitude.** Local magnitude is useful for suitable regional recordings. Moment magnitude uses seismic moment to compare earthquakes across a wider range of sizes [@usgsMagnitudeIntensity].

**Magnitude and radiated energy.** A one-unit increase in magnitude corresponds to roughly 32 times the radiated energy by the usual rule of thumb. The actual energy depends on the event [@usgsMagnitudeIntensity].

**Not all volcanoes are at plate boundaries** — Yellowstone, Hawaii are intraplate (hotspot). Intraplate volcanoes can produce large events: Yellowstone's last supereruption was VEI 8.

**Lahar vs lava flow** — Lahars are cold mudflows (rainwater + ash). They travel far, fast, and can happen long after eruption ends (rain remobilizes ash deposits). Lava is molten rock. Lahars historically kill more people (Nevado del Ruiz 1985: 23,000 dead from lahar, not lava).

**Tsunami from earthquake** — Not all earthquakes cause tsunamis. Tsunamis require: large Mw (≥7.5 typically), shallow focal depth (<50 km), significant seafloor displacement (vertical), ocean above. Strike-slip faults produce little vertical displacement → minimal tsunami. Reverse/thrust faults (Sumatra 2004, M9.1) → catastrophic tsunamis.

## Related field evidence and processes

- [Fault scarps and landform interpretation](FAULT-SCARPS-AND-LANDFORM-INTERPRETATION.md)
