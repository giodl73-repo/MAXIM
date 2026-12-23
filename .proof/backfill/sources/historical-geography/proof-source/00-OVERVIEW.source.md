---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/historical-geography/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/historical-geography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:historical-geography:overview
kind: guide
module: historical-geography
section: historical-geography
title: Historical Geography and the Feudal World - Overview
status: source-custody
source_custody: partial
current_path: historical-geography/00-OVERVIEW.md
canonical_path: historical-geography/00-OVERVIEW.md
backsource_ids: [proof-backfill:historical-geography:00-overview, git-history:historical-geography:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Historical Geography & the Feudal World — Overview

## The Big Picture: What a Medieval Map Actually Shows

Susan Reynolds argues that later legal categories can obscure how property and political obligations actually worked in medieval Europe [@historical-geography-source-00].

Modern maps show **states** — sovereign territories with fixed borders, administered uniformly.
Medieval maps show **claims** — overlapping webs of personal obligation, dynastic accident, and contested right.

```
MODERN STATE MODEL:
  FRANCE
    - One sovereign
    - One legal system
    - Fixed borders
    - Uniform administration
    - Citizens owe allegiance to the state

MEDIEVAL FEUDAL MODEL:
  King of France holds:
    - Ile-de-France (demesne)

  The same king also claims suzerainty over:
    - Duke of Normandy (also King of England by personal union)
    - Count of Champagne
    - Duke of Aquitaine (Plantagenet marriage tie)
    - Duke of Burgundy (cadet branch)
    - Count of Toulouse (claims disputed)

  Each owes knight service and suit of court,
  but each may ignore the obligation in practice.
```

The fundamental difference: **feudalism is a personal relationship system**, not a territorial one.
A county belongs to whoever the count is sworn to — and the count's heir may owe allegiance somewhere else.

---

## Transfer Mechanisms — How Territory Moves

```
CONQUEST:
  House A holds County X -> House B holds County X

INHERITANCE:
  Count dies without male heir -> eldest son, daughter, or nearest agnate
  (varies by law; see below)

MARRIAGE:
  Lady holds Duchy Y by inheritance -> husband gains rights jure uxoris
  ("by right of wife")

PURCHASE:
  Count needs cash -> buyer receives land outright or as pledge
  (crusade finance and Treaty of Paris examples)

ELECTION:
  Throne vacant -> electors choose new ruler
  (HRE, Poland, Papacy, and some lordships)

ESCHEAT:
  Vassal dies without heirs, or is convicted of treason -> lord reclaims fief

CRUSADE GRANT:
  Crusade targets territory -> leader receives fiefs from conquered territory
  (Outremer, Albigensian Crusade, Teutonic conquests)
```

---

## The Feudal Pyramid

```
                    EMPEROR / HIGH KING
                    (claims overlordship; enforces erratically)

             DUKE / ARCHBISHOP    PRINCE / ELECTOR    MARQUIS / COUNT
             (great vassals)       (top tier)          (medium lord)

             Counts / Viscounts    Barons / Castellans    Minor lords

             Knights / Sergeants   Free peasants

             Serfs / Villeins
```

**Key insight:** Each level owes the level above:
- **Military service** (primary — the whole point)
- **Counsel** (attend the lord's court, give advice)
- **Aid** (money payments on four specific occasions — see 01-FEUDAL-MECHANICS)

The level above owes back:
- **Protection** (defend the vassal against enemies)
- **Justice** (the court resolves disputes)
- **Non-interference** (don't invade your own vassal's territory)

When these obligations broke down — which was constantly — you got warfare.

---

## Why Medieval Maps Look Nothing Like Modern Ones

### Problem 1: Personal Union
A single person holds multiple titles inherited or won separately.
```
Edward III of England (r. 1327–1377):
  King of England
  Duke of Aquitaine (as vassal of France)
  Claimant to the throne of France (through his mother Isabella)
  → This contradiction triggered the Hundred Years War
```

### Problem 2: Sub-infeudation
A lord grants a fief to a vassal who grants sub-fiefs to sub-vassals.
The grantor of the sub-fief now stands between the king and the sub-vassal.
Quia Emptores (1290, England) stopped this — but only in England.

### Problem 3: Allodial Land
Land held outright with no overlord. The exception that proves the rule.
```
  FEUDAL LAND:           ALLODIAL LAND:
  Lord → Vassal          Owner holds free
  (service owed)         (no service owed)
  Most land in           Rarer — old Frankish
  feudal Europe          freeholders, some
                         Swiss communes,
                         Norwegian odal rights
```

### Problem 4: Competing Claims
Two lords can both have legitimate (to them) claims to the same territory.
Neither claim is necessarily fraudulent — they derive from different transfer events.

### Problem 5: Ecclesiastical Enclaves
Bishoprics and abbeys hold land as quasi-secular lords.
The bishop is both a spiritual official (appointed by Church) and a feudal lord (owes knight service).
The Investiture Controversy was entirely about this contradiction.

---

## Time Scope

This library covers approximately **500–1600 CE** as the core period with earlier backstory where essential.

```
500   -------+---------------------------------------------+------- 1600
             |                                             |
        Justinian I                                  Spanish conquest
        (Eastern Rome                                of Americas;
         survives)                                   Ottoman peak;
                                                     Reformation
             |                                             |
         ~600: Islam emerges
         ~700: Arab Caliphate at maximum extent
         ~800: Charlemagne / Carolingian Empire
         ~900: Viking age peak; feudal fragmentation in France
         ~1000: Seljuk Turks emerge; Kievan Rus peak
         ~1066: Norman Conquest of England
         ~1095: First Crusade called
         ~1200: Mongol expansion begins
         ~1300: Bubonic plague precursor conditions
         ~1347: Black Death devastates Europe
         ~1453: Fall of Constantinople
         ~1492: Columbus / end of Reconquista
         ~1517: Reformation begins
```

---

## Index of Regions in This Library

| File | Region | Core Period | Key Tension |
|------|---------|-------------|-------------|
| `01-FEUDAL-MECHANICS.md` | Conceptual framework | 800–1400 | How the system actually worked |
| `02-TITLE-GLOSSARY.md` | Reference | All | What every title means |
| `03-WESTERN-EUROPE.md` | France, Iberia, England, Italy | 900–1500 | Capetian expansion, Reconquista, Plantagenets |
| `04-HOLY-ROMAN-EMPIRE.md` | German-speaking core | 962–1648 | Fragmentation vs centralization |
| `05-SCANDINAVIA-NORSE.md` | Scandinavia + Norse diaspora | 793–1397 | Viking expansion, three-kingdom consolidation |
| `06-SILESIA-BORDERLANDS.md` | Central European micro-territories | 900–1740 | Habsburg title accumulation |
| `07-EASTERN-EUROPE.md` | Poland, Bohemia, Hungary, Baltic | 900–1550 | Jagiellonian, Hussite, Ottoman pressure |
| `08-BYZANTINE-EMPIRE.md` | Eastern Roman successor | 330–1453 | Contraction, revival, final fall |
| `09-ISLAMIC-CALIPHATES.md` | Caliphates + regional sultanates | 632–1500 | Succession crisis, fragmentation, reconstitution |
| `10-RUSSIA-RUTHENIAN.md` | Rus principalities → Muscovy | 862–1584 | Mongol yoke, Moscow's rise |
| `11-MONGOL-EMPIRE.md` | Steppe empire + four khanates | 1206–1370 | Unification, conquest, divergent Islamization |
| `12-CRUSADES-LEVANT.md` | Outremer | 1096–1291 | Crusader states, Saladin, military orders |
| `13-AFRICA-KINGDOMS.md` | Sub-Saharan Africa | 700–1600 | Trade routes, Islamic vector, Mansa Musa |
| `14-SOUTH-ASIA-MEDIEVAL.md` | India | 600–1700 | Delhi Sultanate, Mughals, Marathas |
| `15-EAST-ASIA-FEUDAL.md` | China, Japan, Korea | 600–1800 | Dynastic cycle, shogunate, Joseon |
| `16-AMERICAS-PRE-COLUMBIAN.md` | Americas | 900–1521 | Aztec, Inca, Maya, Haudenosaunee |
| `17-OTTOMAN-RISE.md` | Ottoman Empire | 1299–1566 | Beylik to world power |

---

## How to Read a Feudal Political Map

**Step 1:** Identify the title-holder, not the territory name.
"Burgundy" means nothing without knowing *which* Burgundy and *who holds it right now*.

**Step 2:** Identify the overlord chain.
Who does this count owe homage to? Is that duke also a king somewhere else?

**Step 3:** Identify contested borders.
Almost every border on a medieval map is contested by at least one party.

**Step 4:** Note the date.
A map from 1200 and a map from 1300 of "France" look almost nothing alike.

**Step 5:** Ask what just happened.
Most maps are snapshots after a key event: a battle, a marriage, a death without heirs.

---

## Common Confusion Points

**"Holy Roman Empire" ≠ contiguous territory**
The HRE was a patchwork of hundreds of entities — free cities, prince-bishoprics, counties, duchies — with varying relationships to imperial authority. Some ignored the emperor entirely.

**"England" vs "Britain" vs "Great Britain"**
England is one kingdom. Wales was conquered 1282. Scotland was independent until 1603 (Union of Crowns) and 1707 (Act of Union). "Britain" before 1603 is anachronistic.

**"France" as Capetian demesne**
In 1000 CE, the King of France directly controlled roughly the Île-de-France — Paris and surroundings. The rest was held by powerful vassals who did as they pleased. "France" as a unified kingdom is an achievement of 1453+, not a starting condition.

**"Byzantine Empire" ≠ self-description**
The Byzantines called themselves the Roman Empire (Βασιλεία Ῥωμαίων). "Byzantine" is a historiographic term coined in the 16th century. They considered themselves the direct continuation of Rome.

**Dates of "falls" are contested**
The "fall of Rome" is 476 CE (traditional), 480 CE, or maybe never — the Eastern Empire continued. "Fall of Constantinople" is clear (1453) but Byzantines had been contracted to a city-state for decades before.

**Regnal years vs calendar years**
Medieval dating often uses regnal years ("in the 14th year of Edward III"). Converting to calendar years requires knowing when the king's reign started — and those dates are sometimes themselves disputed.

See also [Andean Settlement and Exchange](20-ANDEAN-SETTLEMENT-EXCHANGE.md).

See also [Swahili Coast Ports](19-SWAHILI-COAST-PORTS.md).

See also [Haitian Revolution](18-HAITIAN-REVOLUTION.md).

See also [Ethiopia and the Red Sea](21-ETHIOPIA-RED-SEA.md).

See also [The Philippine Archipelago Before Spanish Rule](22-PHILIPPINE-ARCHIPELAGO.md).

See also [Caribbean Plantation Economies](23-CARIBBEAN-PLANTATION-ECONOMIES.md).

See also [Hausa City-States](24-HAUSA-CITY-STATES.md).

See also [Bengal Delta Settlement History](25-BENGAL-DELTA-SETTLEMENT.md).

See also [Trans-Saharan Caravan Towns](26-TRANS-SAHARAN-CARAVAN-TOWNS.md).

See also [Great Lakes Kingdoms](27-GREAT-LAKES-KINGDOMS.md).

See also [Maritime Southeast Asian Commercial Networks](28-MARITIME-SOUTHEAST-ASIAN-TRADE.md).

See also [Historical Geography of Divided Cities](29-HISTORICAL-GEOGRAPHY-DIVIDED-CITIES.md).

See also [Sahelian River Cities](30-SAHELIAN-RIVER-CITIES.md).

See also [Pacific Island Settlement and Voyaging](31-PACIFIC-ISLAND-SETTLEMENT.md).

See also [The Rural–Urban Fringe](32-RURAL-URBAN-FRINGE.md).

See also [Caucasus Trade Corridors](33-CAUCASUS-TRADE-CORRIDORS.md).

See also [Acadian Displacement and Settlement](34-ACADIAN-DISPLACEMENT-SETTLEMENT.md).

See also [Border River Communities](35-BORDER-RIVER-COMMUNITIES.md).

See also [Central Asian Oasis Settlements](36-CENTRAL-ASIAN-OASES.md).

See also [The Great Migration in the United States](37-GREAT-MIGRATION-UNITED-STATES.md).

See also [Urban Heat and Neighborhood Geography](38-URBAN-HEAT-NEIGHBORHOODS.md).

See also [Madagascar and Western Indian Ocean Networks](39-MADAGASCAR-INDIAN-OCEAN.md).

See also [Rivers and Borders in Mainland Southeast Asia](40-RIVERS-BORDERS-MAINLAND-SOUTHEAST-ASIA.md).

See also [Rural Depopulation and Service Access](41-RURAL-DEPOPULATION-SERVICE-ACCESS.md).

See also [Indigenous Australian Trade and Exchange](42-INDIGENOUS-AUSTRALIAN-TRADE.md).

See also [Baltic Port Cities and Commercial Law](43-BALTIC-PORTS-COMMERCIAL-LAW.md).

See also [Historic Rail Corridors and Settlement](44-HISTORIC-RAIL-CORRIDORS.md).

See also [Mexican Revolution and Regional Land Reform](45-MEXICAN-REVOLUTION-LAND-REFORM.md).

See also [North Atlantic Fishing Settlements](46-NORTH-ATLANTIC-FISHING-SETTLEMENTS.md).

See also [Island Capitals and Centralization](47-ISLAND-CAPITALS-CENTRALIZATION.md).

See also [Historical Periodization and Dynastic Chronologies](100-DYNASTIC-CHRONOLOGIES.md).

See also [Central Asian Mountain Corridors and Intermontane Basins](101-CENTRAL-ASIAN-MOUNTAIN-CORRIDORS.md).

See also [West African Savanna Routes and Seasonal Water](102-WEST-AFRICAN-SEASONAL-ROUTES.md).

See also [Using National Biographical Dictionaries in Historical Research](103-NATIONAL-BIOGRAPHIES-HISTORICAL-RESEARCH.md).

See also [Old Kingdom Egypt and Provincial Administration](104-OLD-KINGDOM-EGYPT-PROVINCIAL-ADMIN.md).

See also [Achaemenid Imperial Routes and Provincial Centers](105-ACHAEMENID-ROUTES-CENTERS.md).

See also [Medieval Iberia and Shifting Frontier Zones](106-MEDIEVAL-IBERIAN-FRONTIERS.md).

See also [Napoleonic Administrative Reform in the German States](107-NAPOLEONIC-GERMAN-ADMINISTRATION.md).

See also [Goryeo Korea and Regional Elites](108-GORYEO-REGIONAL-ELITES.md).

See also [Southern Song China and Maritime Trade](109-SOUTHERN-SONG-MARITIME-TRADE.md).

See also [The Timurid Realms and Urban Patronage](110-TIMURID-REALMS-URBAN-PATRONAGE.md).

See also [Oyo and Regional Political Authority](111-OYO-REGIONAL-AUTHORITY.md).

See also [Asante and Provincial Authority](112-ASANTE-PROVINCIAL-AUTHORITY.md).

See also [Mississippian Polities and Regional Centers](113-MISSISSIPPIAN-POLITIES-CENTERS.md).

See also [Upper Canada and Township Surveying](114-UPPER-CANADA-TOWNSHIP-SURVEYING.md).

See also [Colonial Quito and Textile Districts](115-COLONIAL-QUITO-TEXTILE-DISTRICTS.md).

See also [Lapita Settlement and the Western Pacific](116-LAPITA-SETTLEMENT-WESTERN-PACIFIC.md).

See also [Border Changes and Historical Atlas Conventions](117-HISTORICAL-ATLAS-BORDER-CONVENTIONS.md).

See also [Eastern Mediterranean Islands and Shipping Regions](118-EASTERN-MEDITERRANEAN-ISLAND-SHIPPING.md).

See also [The Liaoxi Corridor and Northeast China’s Coastal Passes](119-LIAOXI-CORRIDOR-COASTAL-PASSES.md).

See also [Merchant Careers and Apprenticeship in Early Modern Antwerp](120-ANTWERP-MERCHANT-APPRENTICESHIP.md).

See also [Middle Kingdom Egypt and Nile Frontier Forts](121-MIDDLE-KINGDOM-NILE-FORTS.md).

See also [Greek Colonies in the Western Mediterranean](122-GREEK-COLONIES-WESTERN-MEDITERRANEAN.md).

See also [Baltic Crusades and Settlement Institutions](123-BALTIC-CRUSADES-SETTLEMENT.md).

See also [The Nineteenth-Century Irish Land Question](124-IRISH-LAND-QUESTION-NINETEENTH-CENTURY.md).

See also [Chosŏn Korea and Provincial Administration](125-CHOSON-PROVINCIAL-ADMINISTRATION.md).

See also [The Delhi Sultanate and Regional States](126-DELHI-SULTANATE-REGIONAL-STATES.md).

See also [Tibetan Polities and Mongol Patronage](127-TIBETAN-POLITIES-MONGOL-PATRONAGE.md).

See also [Aksumite Ports, Coinage, and Red Sea Exchange](128-AKSUM-PORTS-COINAGE-RED-SEA.md).

See also [Dahomey and the Abomey Court](129-DAHOMEY-ABOMEY-COURT.md).

See also [Cape Colony Frontier Districts](130-CAPE-COLONY-FRONTIER-DISTRICTS.md).

See also [Pueblo Communities Before Spanish Colonization](131-PUEBLO-COMMUNITIES-BEFORE-COLONIZATION.md).

See also [U.S. Reconstruction and Local Government](132-RECONSTRUCTION-LOCAL-GOVERNMENT.md).

See also [Tiwanaku Settlements Around Lake Titicaca](133-TIWANAKU-TITICACA-SETTLEMENTS.md).

See also [The Brazilian Mining Captaincies](134-BRAZILIAN-MINING-CAPTAINCIES.md).

See also [Tongan Maritime Influence and Island Networks](135-TONGAN-MARITIME-ISLAND-NETWORKS.md).

See also [Historical Regions and Present-Day Place Names](100-HISTORICAL-REGIONS-PLACE-NAMES.md).

See also [River Mouths and Harbor Networks on the Upper Guinea Coast](101-UPPER-GUINEA-RIVER-HARBORS.md).

See also [Andean Altitudinal Zones and Travel Routes](102-ANDEAN-ALTITUDINAL-TRAVEL.md).

See also [Hellenistic Kingdoms after Alexander](103-HELLENISTIC-SUCCESSOR-KINGDOMS.md).

See also [Regional Assemblies in the Polish-Lithuanian Commonwealth](104-COMMONWEALTH-REGIONAL-ASSEMBLIES.md).

See also [Finland under Russian Imperial Rule](105-FINLAND-RUSSIAN-EMPIRE.md).

See also [Japan’s Kamakura Period and Warrior Government](106-KAMAKURA-WARRIOR-GOVERNMENT.md).

See also [The Deccan Sultanates and Fortress Capitals](107-DECCAN-FORTRESS-CAPITALS.md).

See also [Konbaung Rule and Frontier Administration](108-KONBAUNG-FRONTIER-ADMINISTRATION.md).

See also [Medieval Mali and Its Regional Centers](109-MEDIEVAL-MALI-REGIONAL-CENTERS.md).

See also [The Sokoto Caliphate and Its Emirates](110-SOKOTO-CALIPHATE-EMIRATES.md).

See also [Zambezi Prazos and Local Power](111-ZAMBEZI-PRAZOS.md).

See also [The Spanish Mission System in Alta California](112-ALTA-CALIFORNIA-MISSION-SYSTEM.md).

See also [Great Plains Homesteading and Land Offices](113-GREAT-PLAINS-HOMESTEAD-LAND-OFFICES.md).

See also [Inca Imperial Provinces and Administrative Centers](114-INCA-PROVINCES-ADMINISTRATIVE-CENTERS.md).

See also [Provincial Government in the Empire of Brazil](115-EMPIRE-BRAZIL-PROVINCIAL-GOVERNMENT.md).

See also [The Hawaiian Kingdom and District Administration](116-HAWAIIAN-KINGDOM-DISTRICTS.md).

See also [Polder Geography in the Low Countries](136-LOW-COUNTRIES-POLDERS.md).

See also [Indian Ocean Monsoon Routes and Sailing Seasons](137-INDIAN-OCEAN-MONSOON-ROUTES.md).

See also [Old Babylonian Kingdoms and City Networks](138-OLD-BABYLONIAN-CITY-NETWORKS.md).

See also [Roman Municipal Settlement in North Africa](139-ROMAN-NORTH-AFRICAN-TIMGAD.md).

See also [The Habsburg Military Frontier](140-HABSBURG-MILITARY-FRONTIER.md).

See also [Postwar Housing Reconstruction in Western Europe](141-POSTWAR-HOUSING-WESTERN-EUROPE.md).

See also [Ryukyu Kingdom and Maritime Diplomacy](142-RYUKYU-MARITIME-DIPLOMACY.md).

See also [Abbasid Provincial Tax Administration](143-ABBASID-PROVINCIAL-TAXATION.md).

See also [Nguyễn Provincial Administration and Territorial Integration](144-NGUYEN-PROVINCIAL-ADMINISTRATION.md).

See also [Gao as a Songhai River Capital](145-GAO-SONGHAI-RIVER-CAPITAL.md).

See also [Buganda and Nineteenth-Century Diplomacy](146-BUGANDA-DIPLOMACY-NINETEENTH-CENTURY.md).

See also [The Central African Federation and Territorial Politics](147-CENTRAL-AFRICAN-FEDERATION.md).

See also [Grand Portage and Great Lakes Fur Trade Posts](148-GRAND-PORTAGE-FUR-TRADE-POST.md).

See also [The Chicago Defender and the Great Migration](149-CHICAGO-DEFENDER-GREAT-MIGRATION.md).

See also [New Granada and Regional Jurisdictions](150-NEW-GRANADA-REGIONAL-JURISDICTIONS.md).

See also [Patagonian Frontier Settlement in Magallanes](151-MAGALLANES-FRONTIER-SETTLEMENT.md).

See also [Māori Land Court and Settlement Records](152-MAORI-LAND-COURT-RECORDS.md).

See also [North Sea Fishing Grounds and Coastal Ports](153-NORTH-SEA-FISHING-PORTS.md).

See also [North American Portages and Inland Navigation](154-NORTH-AMERICAN-PORTAGES.md).

See also [Neo-Assyrian Provincial Organization](155-NEO-ASSYRIAN-PROVINCES.md).

See also [Urban Change in Late Antique Jerash](156-LATE-ANTIQUE-JERASH.md).

See also [Ottoman Hungary and Border Administration](157-OTTOMAN-HUNGARY-BORDERS.md).

See also [Postwar Population Transfers in Central Europe](158-CENTRAL-EUROPE-POPULATION-TRANSFERS.md).

See also [The Qing Empire and Inner Asian Frontiers](159-QING-INNER-ASIAN-FRONTIERS.md).

See also [Safavid Iran and Provincial Power](160-SAFAVID-PROVINCIAL-POWER.md).

See also [The Sulu Sultanate and Maritime Trading Settlements](161-SULU-TRADING-SETTLEMENTS.md).

See also [Kanem-Bornu and Its Changing Capitals](162-KANEM-BORNU-CAPITALS.md).

See also [Merina Highland Administration and Royal Authority](163-MERINA-HIGHLAND-ADMINISTRATION.md).

See also [Thiès and West African Colonial Railway Towns](164-THIES-COLONIAL-RAILWAY-TOWN.md).

See also [Newfoundland Outports and Seasonal Settlement](165-NEWFOUNDLAND-OUTPORT-SEASONS.md).

See also [Municipal Administration in Puerto Rico after 1898](166-PUERTO-RICO-MUNICIPAL-ADMINISTRATION-1898.md).

See also [The Viceroyalty of the Río de la Plata](167-RIO-DE-LA-PLATA-VICEROYALTY.md).

See also [Chilean Nitrate Districts and Company Towns](168-CHILEAN-NITRATE-COMPANY-TOWNS.md).

See also [Australian Pastoral Districts and Land Tenure](169-AUSTRALIAN-PASTORAL-LAND-TENURE.md).

See also [Caravan Stages from Sijilmasa to Taghaza](170-SIJILMASA-TAGHAZA-CARAVAN-STAGES.md).

See also [Transhumance Between Pindus and Thessaly](171-TRANSHUMANCE-BETWEEN-PINDUS-AND-THESSALY.md).

See also [Rome’s Latin Colonies and the Levies of 209 BCE](173-LATIN-COLONIES-AND-LEVIES-IN-209-BCE.md).

See also [Refugee Settlement in Greek Macedonia in the 1920s](175-REFUGEE-SETTLEMENT-IN-GREEK-MACEDONIA.md).

See also [Ayutthaya and River Commerce](176-AYUTTHAYA-AND-RIVER-COMMERCE.md).

See also [Apalachee and Mission San Luis](178-APALACHEE-AND-MISSION-SAN-LUIS.md).

See also [Manaus, Belém, and Amazonian Rubber](179-MANAUS-BELEM-AND-AMAZONIAN-RUBBER.md).

See also [Uyuni and the Antofagasta Railway](180-UYUNI-AND-THE-ANTOFAGASTA-RAILWAY.md).

See also [Māori Urban Migration and Housing](181-MAORI-URBAN-MIGRATION-AND-HOUSING.md).

See also [St Helena and South Atlantic Provisioning](ST-HELENA-AND-SOUTH-ATLANTIC-PROVISIONING.md).

See also [Kutná Hora and Bohemian Mining Law](KUTNA-HORA-AND-BOHEMIAN-MINING-LAW.md).

See also [Montevideo and Uruguayan Customs Revenue](MONTEVIDEO-AND-URUGUAYAN-CUSTOMS-REVENUE.md).

See also [Provincial Councils in Colonial Fiji](PROVINCIAL-COUNCILS-IN-COLONIAL-FIJI.md).

See also [Papuan Patrol Posts and District Government](PAPUAN-PATROL-POSTS-AND-DISTRICT-GOVERNMENT.md) and [Decolonization in the Pacific Islands](224-DECOLONIZATION-IN-THE-PACIFIC-ISLANDS.md).

See also [Reconstructing Council Decisions from Municipal Minutes](RECONSTRUCTING-COUNCIL-DECISIONS-FROM-MINUTES.md).

See also [Dutch Water Boards in Early Modern Holland](DUTCH-WATER-BOARDS-IN-EARLY-MODERN-HOLLAND.md).

See also [Senegambian Peanut-Growing Districts](SENEGAMBIAN-PEANUT-GROWING-DISTRICTS.md).

See also [Guano Islands and Peruvian Export Administration](GUANO-ISLANDS-AND-PERUVIAN-EXPORT-ADMINISTRATION.md).

See also [Samoan Plantation Districts](SAMOAN-PLANTATION-DISTRICTS.md).

See also [Ancient Egypt’s kingdoms and intermediate periods](184-ANCIENT-EGYPTS-KINGDOMS-AND-INTERMEDIATE-PERIODS.md).

See also [Cities of the Indus civilization](186-CITIES-OF-THE-INDUS-CIVILIZATION.md).

See also [Indigenous North American societies before European colonization](199-INDIGENOUS-NORTH-AMERICAN-SOCIETIES-BEFORE-EUROPEAN-COLONIZATION.md).

See also [Cities and states in ancient Mesopotamia](185-CITIES-AND-STATES-IN-ANCIENT-MESOPOTAMIA.md).

See also [The Maurya Empire](190-THE-MAURYA-EMPIRE.md).

See also [Ancient Mesoamerica](197-ANCIENT-MESOAMERICA.md).

See also [The Greek polis](188-THE-GREEK-POLIS.md).

See also [The Gupta Empire](189-THE-GUPTA-EMPIRE.md).

See also [Cities and rulers in the Classic Maya world](198-CITIES-AND-RULERS-IN-THE-CLASSIC-MAYA-WORLD.md).

See also [Rome from Republic to Principate](187-ROME-FROM-REPUBLIC-TO-PRINCIPATE.md).

See also [Delhi Sultanate patronage at the Qutb complex](193-DELHI-SULTANATE-PATRONAGE-AT-THE-QUTB-COMPLEX.md).

See also [Tribute in the Aztec Empire](202-TRIBUTE-IN-THE-AZTEC-EMPIRE.md).

See also [Coalfields and industrial regions in Europe](191-COALFIELDS-AND-INDUSTRIAL-REGIONS-IN-EUROPE.md).

See also [Trading ports of the Strait of Malacca](195-TRADING-PORTS-OF-THE-STRAIT-OF-MALACCA.md).

See also [Railroad land grants and US westward expansion](200-RAILROAD-LAND-GRANTS-AND-US-WESTWARD-EXPANSION.md).

See also [Urban corridors](183-URBAN-CORRIDORS.md).

See also [The Berlin Conference of 1884–1885](196-THE-BERLIN-CONFERENCE-OF-1884-1885.md).

See also [Printing and examinations in Song China](194-PRINTING-AND-EXAMINATIONS-IN-SONG-CHINA.md).

See also [The Erie Canal and New York’s hinterland](201-THE-ERIE-CANAL-AND-NEW-YORKS-HINTERLAND.md).

See also [The Rhine–Meuse–Scheldt delta as a port region](182-THE-RHINE-MEUSE-SCHELDT-DELTA-AS-A-PORT-REGION.md).

See also [Venetian trade with Alexandria](192-VENETIAN-TRADE-WITH-ALEXANDRIA.md).

See also [Byzantine court diplomacy](203-BYZANTINE-COURT-DIPLOMACY.md).

See also [The Mughal Empire](204-MUGHAL-EMPIRE.md).

See also [The Inca road system and its landscapes](205-INCA-ROAD-SYSTEM-AND-ITS-LANDSCAPES.md).

See also [The Crusades](206-CRUSADES.md).

See also [British rule in India](207-BRITISH-RULE-IN-INDIA.md).

See also [Spanish America](208-SPANISH-AMERICA.md).

See also [Free and imperial cities of the Holy Roman Empire](209-FREE-AND-IMPERIAL-CITIES-OF-THE-HOLY-ROMAN-EMPIRE.md).

See also [Independent India and partition](210-INDEPENDENT-INDIA-AND-PARTITION.md).

See also [Portuguese America](211-PORTUGUESE-AMERICA.md).

See also [Medieval European cities](212-MEDIEVAL-EUROPEAN-CITIES.md).

See also [Imperial China](213-IMPERIAL-CHINA.md).

See also [The Thirteen Colonies](214-THIRTEEN-COLONIES.md).

See also [Mediterranean grain routes](215-MEDITERRANEAN-GRAIN-ROUTES.md).

See also [Tributary diplomacy in East Asia](216-TRIBUTARY-DIPLOMACY-IN-EAST-ASIA.md).

See also [Abolition in the Americas](217-ABOLITION-IN-THE-AMERICAS.md).

See also [West African empires](218-WEST-AFRICAN-EMPIRES.md).

See also [The arrival of the Black Ships in Japan](219-ARRIVAL-OF-BLACK-SHIPS-IN-JAPAN.md).

See also [The Louisiana Purchase and territorial government](220-LOUISIANA-PURCHASE-AND-TERRITORIAL-GOVERNMENT.md).

See also [The Strait of Gibraltar and nearby port cities](221-STRAIT-OF-GIBRALTAR-AND-NEARBY-PORT-CITIES.md).

See also [The 1848 revolutions in Vienna](222-1848-REVOLUTIONS-IN-VIENNA.md).

See also [The transfer of power in the Dutch East Indies](223-TRANSFER-OF-POWER-IN-THE-DUTCH-EAST-INDIES.md).

See also [The Tang dynasty](THE-TANG-DYNASTY.md).

See also [The American Revolution](THE-AMERICAN-REVOLUTION.md).

See also [The Italian Renaissance and its states](THE-ITALIAN-RENAISSANCE-AND-ITS-STATES.md).

See also [The Northern and Southern Song dynasties](THE-NORTHERN-AND-SOUTHERN-SONG-DYNASTIES.md).

See also [The United States Civil War](THE-UNITED-STATES-CIVIL-WAR.md).

See also [The French Revolution](THE-FRENCH-REVOLUTION.md).

See also [The Yuan dynasty](THE-YUAN-DYNASTY.md).

See also [Reconstruction in the United States](RECONSTRUCTION-IN-THE-UNITED-STATES.md).

See also [The Napoleonic Wars and European coalitions](THE-NAPOLEONIC-WARS-AND-EUROPEAN-COALITIONS.md).

See also [The Ming dynasty](THE-MING-DYNASTY.md).

See also [Canadian Confederation](CANADIAN-CONFEDERATION.md).

See also [European imperialism in Africa](EUROPEAN-IMPERIALISM-IN-AFRICA.md).

See also [Colonial rule in Southeast Asia](COLONIAL-RULE-IN-SOUTHEAST-ASIA.md).

See also [Atlantic port cities and forced migration](ATLANTIC-PORT-CITIES-AND-FORCED-MIGRATION.md).

See also [Independence movements in Africa](INDEPENDENCE-MOVEMENTS-IN-AFRICA.md).

See also [Pacific labor migration to New Zealand](PACIFIC-LABOR-MIGRATION-TO-NEW-ZEALAND.md).

See also [The War of the Pacific and coastal borders](THE-WAR-OF-THE-PACIFIC-AND-COASTAL-BORDERS.md).

See also [Emancipation and apprenticeship in the British Caribbean](EMANCIPATION-AND-APPRENTICESHIP-IN-THE-BRITISH-CARIBBEAN.md).

See also [The history of the Waitangi Tribunal](THE-HISTORY-OF-THE-WAITANGI-TRIBUNAL.md).

See also [The Great Fire of 1892 in St. John's](THE-GREAT-FIRE-OF-1892-IN-ST-JOHNS.md).

See also [Independence movements in Spanish America](INDEPENDENCE-MOVEMENTS-IN-SPANISH-AMERICA.md).

See also [The Korean peninsula in the twentieth century](THE-KOREAN-PENINSULA-IN-THE-TWENTIETH-CENTURY.md).

See also [Interwar Europe](INTERWAR-EUROPE.md).

See also [Australian federation](AUSTRALIAN-FEDERATION.md).

See also [The capture of Rome and Italian unification](THE-CAPTURE-OF-ROME-AND-ITALIAN-UNIFICATION.md).

See also [The history of the Andes](THE-HISTORY-OF-THE-ANDES.md).

See also [The Atlantic slave trade](THE-ATLANTIC-SLAVE-TRADE.md).

See also [United States industrialization](UNITED-STATES-INDUSTRIALIZATION.md).

See also [The 1947–1948 partition of Palestine](THE-1947-1948-PARTITION-OF-PALESTINE.md).

See also [Nauru and the phosphate economy](NAURU-AND-THE-PHOSPHATE-ECONOMY.md).

See also [The making of Bolívar’s Gran Colombia](THE-MAKING-OF-BOLIVARS-GRAN-COLOMBIA.md).

See also [The physical geography of the Okavango Delta](THE-PHYSICAL-GEOGRAPHY-OF-THE-OKAVANGO-DELTA.md).

See also [The referendum on Algerian independence](THE-REFERENDUM-ON-ALGERIAN-INDEPENDENCE.md).

See also [Decolonization in Africa](242-DECOLONIZATION-IN-AFRICA.md).

See also [Malayan Independence](262-MALAYAN-INDEPENDENCE.md).

See also [Burmese Independence](264-BURMESE-INDEPENDENCE.md).

See also [Vietnamese Independence and the First Indochina War](269-VIETNAMESE-INDEPENDENCE-AND-THE-FIRST-INDOCHINA-WAR.md).

See also [Bangladeshi Independence](271-BANGLADESHI-INDEPENDENCE.md).

See also [Bhutan's Transition to Constitutional Monarchy](273-BHUTANS-TRANSITION-TO-CONSTITUTIONAL-MONARCHY.md).

See also [Iran's Constitutional Revolution](275-IRANS-CONSTITUTIONAL-REVOLUTION.md).

See also [The End of the British Mandate in Iraq](276-END-OF-THE-BRITISH-MANDATE-IN-IRAQ.md).

## Related articles

- [From Fuerte Bulnes to Punta Arenas](FROM-FUERTE-BULNES-TO-PUNTA-ARENAS.md)
- [Veracruz and regional alliances in the Mexican Reform War](VERACRUZ-AND-REGIONAL-ALLIANCES-IN-THE-MEXICAN-REFORM-WAR.md)
- [Cane growers and sugar mills in Cuba](CANE-GROWERS-AND-SUGAR-MILLS-IN-CUBA.md)
- [Inquilinaje and landholding in Chile’s Central Valley](INQUILINAJE-AND-LANDHOLDING-IN-CHILES-CENTRAL-VALLEY.md)
- [Mapuche land titles after Chile’s occupation of Araucanía](MAPUCHE-LAND-TITLES-AFTER-CHILES-OCCUPATION-OF-ARAUCANIA.md)
- [Dalcas and maritime connections in Chiloé](DALCAS-AND-MARITIME-CONNECTIONS-IN-CHILOE.md)
- [Valparaíso and Pacific routes in early republican Chile](VALPARAISO-AND-PACIFIC-ROUTES-IN-EARLY-REPUBLICAN-CHILE.md)
- [Mission settlements in Bolivia’s Chiquitos region](MISSION-SETTLEMENTS-IN-BOLIVIAS-CHIQUITOS-REGION.md)
- [Bolivian tin towns and labor at Catavi and Siglo XX](BOLIVIAN-TIN-TOWNS-AND-LABOR-AT-CATAVI-AND-SIGLO-XX.md)
- [Sucre and La Paz in Bolivia’s division of capital functions](SUCRE-AND-LA-PAZ-IN-BOLIVIAS-DIVISION-OF-CAPITAL-FUNCTIONS.md)
- [Indentured labor on coastal sugar estates in Peru](INDENTURED-LABOR-ON-COASTAL-SUGAR-ESTATES-IN-PERU.md)
- [From Tinta to Lake Titicaca in the Túpac Amaru rebellion](FROM-TINTA-TO-LAKE-TITICACA-IN-THE-TUPAC-AMARU-REBELLION.md)
- [Coastal irrigation around Chan Chan in Peru](COASTAL-IRRIGATION-AROUND-CHAN-CHAN-IN-PERU.md)
- [Break-bulk shipping between California and Hawaiʻi](BREAK-BULK-SHIPPING-BETWEEN-CALIFORNIA-AND-HAWAII.md)
- [Colonial survey plans and land parcels in New Zealand](COLONIAL-SURVEY-PLANS-AND-LAND-PARCELS-IN-NEW-ZEALAND.md)
- [Matiu/Somes Island and maritime quarantine in New Zealand](MATIU-SOMES-ISLAND-AND-MARITIME-QUARANTINE-IN-NEW-ZEALAND.md)
- [Vogel railways and settler expansion in New Zealand](VOGEL-RAILWAYS-AND-SETTLER-EXPANSION-IN-NEW-ZEALAND.md)
- [Provincial land revenue and settlement in New Zealand](PROVINCIAL-LAND-REVENUE-AND-SETTLEMENT-IN-NEW-ZEALAND.md)
- [Coastal freight in nineteenth-century New Zealand](COASTAL-FREIGHT-IN-NINETEENTH-CENTURY-NEW-ZEALAND.md)
- [The Leonidas and the beginning of Indian indenture in Fiji](THE-LEONIDAS-AND-THE-BEGINNING-OF-INDIAN-INDENTURE-IN-FIJI.md)
- [Tonga and the end of British protection in 1970](TONGA-AND-THE-END-OF-BRITISH-PROTECTION-IN-1970.md)
- [The United States naval station at Pago Pago](THE-UNITED-STATES-NAVAL-STATION-AT-PAGO-PAGO.md)

## Comparisons across ocean routes

- [Mail routes across the Atlantic and Pacific in the steamship era](MAIL-ROUTES-ACROSS-THE-ATLANTIC-AND-PACIFIC-IN-THE-STEAMSHIP-ERA.md)
