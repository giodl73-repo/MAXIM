---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-BIOGEOGRAPHY.md or promote .proof/backfill/sources/geography/proof-source/04-BIOGEOGRAPHY.source.md after review"
proof_original: "04-BIOGEOGRAPHY.md"
proof_repair_command: "proof backfill 04-BIOGEOGRAPHY.md --output-source .proof/backfill/sources/geography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:geography:biogeography
kind: guide
module: geography
section: geography
title: Biogeography
status: source-custody
source_custody: partial
current_path: geography/04-BIOGEOGRAPHY.md
canonical_path: geography/04-BIOGEOGRAPHY.md
backsource_ids: [proof-backfill:geography:04-biogeography, git-history:geography:04-biogeography]
concepts: [biogeography]
root_concepts: [biogeography]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Biogeography

## The Big Picture

Biogeography asks why species are where they are. The answer requires two
histories: evolutionary (continental drift + speciation) and ecological
(climate, competition, dispersal). The Wallace Line is the canonical example
of continental drift's lasting signature. Island biogeography theory (MacArthur-
Wilson) gave us the quantitative framework that now drives conservation design.
Climate change is now rewriting species distributions in real time.

```
+----------------------------------------------------------------------+
|                    BIOGEOGRAPHY FRAMEWORKS                           |
|                                                                      |
|  HISTORICAL BIOGEOGRAPHY         ECOLOGICAL BIOGEOGRAPHY             |
|  ────────────────────            ─────────────────────               |
|  Continental drift → vicariance  Climate envelope / niche            |
|  Gondwana/Laurasia legacies      Fundamental vs realized niche       |
|  Wallace Line (deep-water        Competitive exclusion               |
|  barrier + realm history)        Dispersal vs barriers               |
|  Paleoclimate refugia                                                |
|                                                                      |
|  ISLAND BIOGEOGRAPHY             CONTEMPORARY CHANGE                 |
|  ────────────────────            ─────────────────────               |
|  MacArthur-Wilson S=f(area,dist) Range shifts (poleward/upslope)     |
|  Equilibrium theory              Phenological mismatch               |
|  SLOSS debate                    Invasive species                    |
|  Conservation applications       Climate debt                        |
+----------------------------------------------------------------------+
```

---

## Section 1: Biogeographic Realms

Biogeographic realms group places by the history of their plants and animals.
The same biome can occur in different realms. For example, the tropical moist
forests of the Amazon and Congo occupy different realms in the terrestrial
ecoregion map [@olson2001ecoregions, Figure 1].

```
  THE EIGHT REALMS (updated Wallace zones):
  ┌────────────────────────────────────────────────────────────────┐
  │ NEARCTIC: N America north of Mexico                            │
  │ Fauna: bison, pronghorn, grizzly, moose, rattlesnakes          │
  │ Connection: Bering Land Bridge (shared species with Palearctic)│
  │                                                                │
  │ NEOTROPICAL: C+S America + Caribbean                           │
  │ Fauna: jaguars, tapirs, capybaras, sloths, toucans, piranhas   │
  │ Isolated 60-3 Ma → unique radiation; Panama land bridge 3 Ma   │
  │ → Great American Biotic Interchange (N fauna → S; armadillos N)│
  │                                                                │
  │ PALEARCTIC: Europe + Asia + N Africa (vast; largest realm)     │
  │ Fauna: lynx, wolf, bear (shared with Nearctic), reindeer       │
  │ Connected to Nearctic (Beringia) + Indomalayan (SE Asia)       │
  │                                                                │
  │ AFROTROPICAL: Sub-Saharan Africa + Madagascar                  │
  │ Fauna: elephants, rhinos, hippos, great apes, lions, giraffes  │
  │ Madagascar: 90% endemic (isolated 88 Ma ago — unique radiation)│
  │ (lemurs; no monkeys, cats, or snakes)                          │
  │                                                                │
  │ INDOMALAYAN: South + SE Asia (India, Indochina, Sunda Shelf)   │
  │ Fauna: Asian elephants, tigers, orangutans, cobras, hornbills  │
  │ Separated from Australia by Wallace Line                       │
  │                                                                │
  │ AUSTRALASIAN: Australia + New Guinea + NZ                      │
  │ Fauna: marsupials (kangaroos, koalas, wombats), monotremes,    │
  │   flightless birds (cassowary, emu, kiwi in NZ)                │
  │ Isolated since ~80-65 Ma (Gondwana breakup)                    │
  │                                                                │
  │ OCEANIAN: Pacific Islands (Hawaii, Polynesia)                  │
  │ Fauna: extreme endemism; sparse mammals; many bird species     │
  │ Reached by over-ocean dispersal only                           │
  │                                                                │
  │ ANTARCTIC: Antarctica                                          │
  └────────────────────────────────────────────────────────────────┘
```

---

## Section 2: The Wallace Line

```
  ALFRED RUSSEL WALLACE (1860s):
  Naturalist collecting in Malay Archipelago observed abrupt fauna
  boundary between Bali-Lombok (just 35km apart) and Borneo-Sulawesi

  ┌────────────────────────────────────────────────────────────────┐
  │  ORIENTAL (Indomalayan) side     │  AUSTRALASIAN side          │
  │  (Bali, Borneo, Java, Sumatra)   │  (Lombok, Sulawesi, etc.)   │
  │                                  │                             │
  │  Tigers, rhinos, elephants       │  Marsupials                 │
  │  Deer, pigs, monkeys             │  Cockatoos, megapodes       │
  │  Pheasants, woodpeckers          │  Monitor lizards (different)│
  │  Asian freshwater fish           │  Australian freshwater fish │
  └────────────────────────────────────────────────────────────────┘

  WHY THE LINE OCCURS:
  Gondwana (southern supercontinent) broke up ~130 Ma
  Australia + New Guinea drifted away from Asia
  → Separate evolutionary lineages for tens of millions of years
  Deep ocean trench between Bali/Borneo (Sunda Shelf, exposed during
  glacial sea level drops) and Lombok/Sulawesi side (Sahul Shelf)
  → Never connected by land even at glacial maxima (120m sea level drop)
  → Even 35km of water = insurmountable barrier for most terrestrial fauna

  REFINEMENTS:
  Lydekker Line: slightly further east (Weber's line bisects Wallacea)
  Wallacea: transition zone between Wallace and Lydekker lines
    → Contains endemic species from both realms + unique regional ones
    (Sulawesi, Maluku, Nusa Tenggara) — high endemism, evolutionary mixing zone
  Weber's Line: balanced point where Oriental and Australian fauna equal

  MARSUPIALS ELSEWHERE:
  ~70 species in S America (opossums): Gondwana origin (South America once
  connected to Australia via Antarctica)
  Fossil marsupials in Europe and N Africa: confirm Gondwana/Laurasia dispersal
```

---

## Section 3: Continental Drift & Species Distributions

```
  VICARIANCE vs DISPERSAL:
  ┌────────────────────────────────────────────────────────────────┐
  │ VICARIANCE: populations separated by geological event          │
  │ (continental drift, mountain uplift, sea level change)         │
  │ → Diverge in isolation → separate species                      │
  │ "Populations were split; evolution diverged in place"          │
  │                                                                │
  │ DISPERSAL: organisms cross barriers by their own movement,     │
  │ wind, ocean current, rafting, or human introduction            │
  │ "Organisms crossed the barrier from elsewhere"                 │
  └────────────────────────────────────────────────────────────────┘

  GONDWANAN DISTRIBUTIONS (classic vicariance examples):
  Ratite birds (ostrich/emu/rhea/cassowary/kiwi/moa): flightless;
    distributed across former Gondwana fragments
    → Vicariance: ancestral bird in Gondwana; continents drifted
    → But molecular evidence now suggests DISPERSAL (neoflightless)
    and sequence of drift events → ongoing debate

  Lungfish: South America, Africa, Australia only (Gondwana fragments)
  Protea plants: South Africa + Australia (Gondwana origin)
  Marsupials: S America + Australia (Gondwana, separated by Antarctica)

  BERING LAND BRIDGE (BERINGIA):
  Land connection N America-Asia during glacial maxima (sea level -120m)
  → Human migration ~15-20 ka BP
  → Mammoth, horse, camel dispersal (horse evolved N America → dispersed to
    Old World via Beringia → went extinct N America ~10 ka BP → returned
    with Spanish conquistadors 1493)
  → Wolf, brown bear, elk movement between realms
```

---

## Section 4: Island Biogeography Theory

```
  MacARTHUR & WILSON (1967): The Theory of Island Biogeography

  THE EQUILIBRIUM MODEL:
  ┌────────────────────────────────────────────────────────────────┐
  │ Species richness on an island = equilibrium between:           │
  │                                                                │
  │ IMMIGRATION RATE: from species pool on mainland                │
  │ → Decreases as more species already present (fewer new)        │
  │ → Higher rate on NEAR islands (shorter dispersal distance)     │
  │                                                                │
  │ EXTINCTION RATE: of species already on island                  │
  │ → Increases as more species (more competition, limited space)  │
  │ → Higher rate on SMALL islands (smaller populations → more     │
  │   vulnerable to stochastic extinction)                         │
  │                                                                │
  │ EQUILIBRIUM: where immigration rate = extinction rate          │
  │ → Turnover continues (different species at same richness)      │
  └────────────────────────────────────────────────────────────────┘

  BRIDGE — SPECIES-AREA AS A POWER LAW (log-log linear):
  S = cA^z is the same mathematical family as Zipf's Law (rank-frequency),
  Pareto distributions, and scale-free networks — all log-log linear
  relationships. Plot log(S) vs log(A) and you get a straight line with
  slope z ≈ 0.25–0.35. This is the same transform you apply to check
  whether network node-degree follows a power law. The mechanistic
  interpretations differ (island biogeography equilibrium vs preferential
  attachment), but the mathematical signature — scale invariance —
  is identical. Consequence: the relationship holds across orders of
  magnitude of area, which is the hallmark of a true power law vs an
  artifact of narrow data range. 10× area → ~2× species; 100× area → ~4×.
  The exponent z varies by taxon and geography but not wildly, suggesting
  a process-level universal rather than a coincidental fit.

  SPECIES-AREA RELATIONSHIP:
  S = cA^z
  S = species richness
  A = area
  c = constant (regional species pool)
  z = ~0.25-0.35 (empirically derived exponent)

  10× area increase → species richness approximately DOUBLES
  90% area loss → lose ~50% of species (slow, depends on z)

  EMPIRICAL VALIDATION:
  Simberloff & Wilson (1969): small mangrove islands in Florida
  fumigated (removed all arthropods); monitored recolonization
  → Species richness returned to predicted equilibrium levels
  → Confirmed immigration-extinction balance and area relationship

  SLOSS DEBATE (Single Large Or Several Small):
  ┌──────────────────────────────────────────────────────────────┐
  │ For reserve design: one large reserve vs several small?      │
  │                                                              │
  │ One large (SL): lower extinction rate per unit area; avoids  │
  │   edge effects; supports large-range species                 │
  │ Several small (SS): more total edge/habitat diversity;       │
  │   insurance against catastrophe; may capture beta diversity  │
  │                                                              │
  │ Modern consensus: LARGE is generally better, BUT the best    │
  │ design depends on the species of concern, connectivity       │
  │ (corridors), and matrix habitat quality                      │
  └──────────────────────────────────────────────────────────────┘

  CONSERVATION APPLICATIONS:
  Habitat fragmentation = island biogeography in terrestrial landscape
  Forest patches in agricultural matrix = islands in a sea
  → Minimum viable reserve size; corridor design
  IUCN uses species-area relationship to estimate extinction rates
```

---

## Section 5: Species Distributions & Niches

```
  BRIDGE — HUTCHINSON'S HYPERVOLUME AS CONSTRAINT SATISFACTION IN R^n:
  The ecological niche is a convex region in an n-dimensional feature
  space where each axis is an environmental variable (temperature,
  precipitation, pH, salinity, prey density, ...). The fundamental
  niche is the feasible region: all points (combinations of conditions)
  where the species can maintain positive population growth. This is
  exactly a constraint satisfaction problem — a polytope defined by
  inequality constraints in R^n. The realized niche is the intersection
  of that polytope with the complement of competitor territories —
  a set intersection in the same space. Species distribution models
  (MaxEnt, Bioclim) are essentially geometric: fit a classifier boundary
  in climate/environment space to the set of occurrence points, then
  project that boundary onto a geographic map. The "climate envelope"
  in SDMs is the bounding box or convex hull of the training data in
  multi-dimensional climate space. Niche conservatism (species tend to
  retain ancestral niche dimensions) means you can use the current
  niche geometry to predict past/future suitable habitat wherever the
  climate conditions map to inside the polytope.

  HUTCHINSON'S N-DIMENSIONAL HYPERVOLUME (1957):
  Ecological niche = all combinations of environmental variables
  within which a species can maintain viable population

  FUNDAMENTAL NICHE: full range of conditions species can tolerate
  REALIZED NICHE: subset actually occupied due to competition/predation

  COMPETITIVE EXCLUSION PRINCIPLE (Gause 1934):
  Two species competing for identical resources cannot coexist
  → One competitively excludes the other (or they diverge — character displacement)

  CHARACTER DISPLACEMENT:
  Darwin's finches in Galápagos: co-occurring species have more
  different bill sizes than on islands where only one occurs
  → Competition drives divergence in resource use
```

---

## Section 6: Productivity & Net Primary Production

```
  NET PRIMARY PRODUCTIVITY (NPP):
  Rate of organic carbon fixation minus plant respiration
  Units: gC/m²/year

  ┌────────────────────────────────────────────────────────────────┐
  │ BIOME NPP RANKING (approximate):                               │
  │ Tropical rainforest: 1000-3500 gC/m²/yr                        │
  │ Tropical seasonal: 600-1500                                    │
  │ Temperate deciduous: 600-800                                   │
  │ Temperate grassland: 200-600                                   │
  │ Boreal forest: 200-500                                         │
  │ Desert: 10-200                                                 │
  │ Tundra: 10-400                                                 │
  │ Open ocean: 50-150 (but vast area → ~50% of global total)      │
  └────────────────────────────────────────────────────────────────┘

  DRIVERS: temperature × moisture (land); light × nutrients (ocean)
  NDVI (Normalized Difference Vegetation Index): satellite-derived
  proxy for vegetation density/greenness; ~0.9 tropical forest, ~0.1 desert

  GLOBAL GREENING TREND:
  NDVI increasing in many areas (~2000s satellite data)
  Drivers: CO₂ fertilization, warming, N deposition, land management
  NOT uniformly positive: tropical greening may coexist with
  biodiversity loss from savanna encroachment
```

---

## Section 6b: Marine Biogeography

```
  OCEAN BIOME STRUCTURE:
  The ocean is divided by depth, light availability, and water mass
  properties — a 3D biogeographic space rather than the 2D surface map
  of terrestrial biogeography.

  PELAGIC ZONES (open water, by depth):
  ┌────────────────────────────────────────────────────────────────┐
  │ EPIPELAGIC (0–200m): "sunlit zone"                             │
  │ Photosynthesis occurs; phytoplankton + zooplankton base;       │
  │ Sea surface temperature determines community composition       │
  │ Tropical gyres: warm, clear, nutrient-poor (marine deserts)    │
  │ Upwelling zones: cold, turbid, nutrient-rich → high NPP        │
  │                                                                │
  │ MESOPELAGIC (200–1000m): "twilight zone"                       │
  │ Dim light; no net photosynthesis; diel vertical migration      │
  │ (organisms migrate up at night to feed, down by day)           │
  │ Enormous biomass — poorly quantified; important carbon pump    │
  │                                                                │
  │ BATHYPELAGIC (1000–4000m): permanent darkness                  │
  │ Cold (~2–4°C), high pressure; scarce food (marine snow)        │
  │ Bioluminescence dominant; anglerfish, viperfish                │
  │                                                                │
  │ ABYSSOPELAGIC (4000–6000m) + HADAL (>6000m, trenches):         │
  │ Extreme pressure; bacterial mats; specialized deep-sea fauna   │
  │ Mariana Trench: >10,000m depth; complete darkness; 1000 bar    │
  └────────────────────────────────────────────────────────────────┘

  BENTHIC ZONES (seafloor):
  Intertidal: most physically stressed (wave action, desiccation);
    high species diversity; biome equivalent changes every few meters
  Neritic (shelf, 0–200m): high productivity; continental fishing zones
  Abyssal plain: ~60% of Earth's surface; low diversity, low density;
    dominated by deposit-feeders; extreme stability (no seasonality)
  Hydrothermal vents: chemosynthesis-based food web; completely
    independent of solar energy; tube worms, vent crabs, vent fish;
    first discovered 1977 (Galapagos Rift); ~300 known vent fields

  MARINE BIOGEOGRAPHIC PROVINCES:
  Longhurst provinces: 54 biogeochemical provinces defined by
    oceanographic + ecological similarity (SST, stratification,
    seasonal productivity cycle)
  CORAL TRIANGLE (Indonesia/Philippines/Papua New Guinea):
    Marine equivalent of tropical rainforest — highest coral species
    richness (~600 coral spp vs ~70 in Caribbean)
    Driven by: long evolutionary history + high habitat heterogeneity
    + stable thermal conditions + complex tidal mixing

  DEEP-SEA ENDEMISM:
  Hadal (trench) fauna are highly endemic: amphipods of Mariana Trench
    ≠ amphipods of Kermadec Trench despite similar conditions
    → Deep isolation comparable to island isolation above the sea
  Vent communities: genetically isolated between vent fields despite
    larval dispersal pathways; speciation on decadal timescales
  Cold seeps: similar to vents but driven by methane/sulfide seepage
    rather than heat; host chemosynthetic communities; wider distribution

  OCEAN WARMING BIOGEOGRAPHY:
  Poleward shifts documented: 59 km poleward per decade (fish stocks)
  Tropicalization: subtropical species colonizing temperate reefs
    (Mediterranean: lionfish, puffer fish, bluespotted cornetfish
     spreading north rapidly)
  Deep-sea warming: abyssal temperatures rising 0.02–0.06°C/decade
    in some basins — tiny absolute change but enormous for organisms
    adapted to thermal stability over millions of years
```

---

## Section 7: Range Shifts & Climate Change

```
  DOCUMENTED RANGE SHIFTS:
  ┌────────────────────────────────────────────────────────────────┐
  │ Mean shift: poleward 17 km/decade + upslope 11m/decade         │
  │ (Parmesan/Yohe 2003; meta-analysis of 1700 species)            │
  │                                                                │
  │ Species-specific variation: some faster, some stagnant         │
  │ → Dispersal ability, habitat connectivity, physiology all      │
  │   mediate response speed                                       │
  │                                                                │
  │ Examples:                                                      │
  │ UK butterflies: ranges shifted N ~50km since 1970s             │
  │ Treelines advancing upslope (Alps, Rockies, Scandinavia)       │
  │ Fish stocks: North Sea cod → northward; tropical reef fish in  │
  │   temperate waters (Mediterranean)                             │
  └────────────────────────────────────────────────────────────────┘

  PHENOLOGICAL MISMATCH:
  Timing shifts are also occurring (earlier spring, later autumn)
  Problem: different species respond at different rates
  Oak leafing vs winter moth emergence vs great tit breeding — if
  food peak (caterpillars) occurs before bird nesting, chicks starve
  → "Trophic mismatch" reduces reproductive success even without
    range change; already documented in multiple systems

  CLIMATE DEBT:
  Communities are not yet in equilibrium with current climate
  (lag due to long-lived organisms, dispersal limitations)
  → Even if warming stabilized today, extinctions would continue
    as slow-dispersers fail to track climate envelope
  Some studies estimate large extinction debts under high-warming scenarios,
    but the range is wide: exposure, dispersal, adaptation, land use, and
    conservation response dominate outcomes. Treat "committed extinction" as
    a scenario-dependent risk signal, not a fixed percentage.

  BIODIVERSITY HOTSPOTS:
  Myers (1988/2000): 36 regions with exceptional concentration of
  endemic species + exceptional threat (habitat loss)
  Cover ~2.5% of land area; home to ~50% of plant species, ~42% of
  vertebrate species as endemics
  Hotspots: SW Australia, Mediterranean Basin, Cape Floristic Region,
    Sundaland, Indo-Burma, Mesoamerica, Tropical Andes, Caribbean, etc.

  INVASIVE SPECIES:
  Successfully invasive species often share traits: phenotypic
  plasticity, r-selected (high reproduction), broad diet, high
  dispersal ability, no co-evolved enemies in new range
  Impacts: ~42% of threatened species on IUCN Red List affected by
  invasive species; ecological + economic costs
  Economic cost: ~$423 billion/year globally (Diagne et al. 2021)
  Examples: brown tree snake (Guam → eliminated 10 bird species);
    zebra mussel (Great Lakes); cane toad (Australia)
```

---

## Decision Cheat Sheet

| Question Type | Use This Frame | What It Tells You |
|---|---|---|
| Why is this lineage here and not there? | Historical biogeography: vicariance, dispersal, realm history | Deep-time geology and barriers explain many present distributions |
| Why does this species stop at this boundary today? | Ecological niche + realized niche | Climate tolerance, competitors, predators, and dispersal barriers set current range |
| How many species should habitat area support? | Species-area relationship, S = cA^z | 10× area often gives roughly 2× species; area loss creates extinction debt |
| Should conservation prefer one large reserve or several small? | Island biogeography + beta diversity + connectivity | Large is usually safer for extinction risk, but networks can capture more habitat diversity |
| Why do islands have many endemic species? | Isolation + founder effects + adaptive radiation | Low immigration and small founding populations accelerate divergence |
| Why is the Wallace Line sharp? | Deep-water barrier plus Indo-Australian realm history | Present water gap is the surface expression of long-separated evolutionary pools |
| Will climate warming simply move species poleward? | Range-shift capacity + habitat connectivity | Only mobile species with reachable habitat can track their climate envelope |
| Is high productivity enough to predict biodiversity? | Energy plus stability, heterogeneity, and history | NPP helps, but reefs and open ocean show productivity is not the whole model |

---

## Cross-References

- [Physical Geography](01-PHYSICAL-GEOGRAPHY.md) supplies the landform and climate controls on species distribution.
- [Climate Zones and Biomes](02-CLIMATE-ZONES.md) frames the biome map that biogeography explains dynamically.
- [Ocean-Atmosphere Coupling](03-OCEAN-ATMOSPHERE.md) connects dispersal and range limits to climate oscillations.
- [Plate Tectonics](../geology/05-PLATE-TECTONICS.md) supplies the continental-drift engine behind historical biogeography.
- [Ecology](../ecology/01-POPULATION-DYNAMICS.md) supplies the population mechanisms behind dispersal, competition, and extinction risk.

## Common Confusion Points

**Island biogeography doesn't predict static communities**: the equilibrium is
dynamic — species are constantly going locally extinct and being replaced by
new immigrants. The NUMBER stays constant; the IDENTITY changes. Turnover
is part of the theory, not a failure of it.

**High NPP ≠ high biodiversity**: the open ocean has ~50% of global NPP but
low per-area biodiversity. Tropical reefs have high biodiversity at low NPP.
Productivity explains species richness in some systems, not others; stability,
heterogeneity, and energy history also matter.

**Wallace Line explains today's fauna, but the cause is deep time**: the 35km
strait between Bali and Lombok today is not what kept the faunas separate —
it's the millions of years of separate evolution on the Gondwana vs Laurasia
fragments. The water is just the current expression of that ancient boundary.

**Range shifts don't prevent extinction**: if a species shifts poleward,
it still needs suitable habitat to shift INTO. If that habitat is fragmented,
degraded, or already occupied, range shift is impossible. Conservation of
habitat corridors is critical for climate adaptation.
