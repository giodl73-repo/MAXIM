---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/economic-history/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/economic-history/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:economic-history:overview
kind: guide
module: economic-history
section: economic-history
title: Economic History - Discipline Overview
status: source-custody
source_custody: partial
current_path: economic-history/00-OVERVIEW.md
canonical_path: economic-history/00-OVERVIEW.md
backsource_ids: [proof-backfill:economic-history:00-overview, git-history:economic-history:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Economic History — Discipline Overview

## The Big Picture

Economic history sits at the intersection of economics (models, quantification) and history (context, narrative, contingency). The field answers questions that neither discipline can answer alone: *Why did sustained growth begin when and where it did? What caused the Great Divergence? How do institutions shape long-run outcomes?*

```
METHODOLOGICAL SPECTRUM
========================

CLIOMETRICS                                    NARRATIVE HISTORY
(New Economic History)                         (Traditional)
        |                                              |
        |                                              |
 Quantitative data                           Document analysis
 Econometric models                          Archival research
 Counterfactual testing                      Contextualization
 Theory-driven hypothesis                    Case-study depth
        |                                              |
        +----------------+---------------------------+
                         |
                   MODERN SYNTHESIS
              (Both required for strong work)
              Fogel: quantitative + archival
              North: institutions + formal models
              Allen: wage data + technology theory
              Acemoglu: regression + natural experiments


KEY JOURNALS
  Journal of Economic History (1941—)
  Economic History Review (1927—)
  Explorations in Economic History
  Journal of Economic Perspectives (synthesis pieces)
```

---

## Cliometrics vs. Narrative History

### Cliometrics — The Quantitative Turn

Coined ~1960 by Stan Reiter. Robert Fogel and Douglass North won the 1993 Nobel for pioneering it.

**Core methodology:**
- Construct historical national accounts, price series, wage data
- Apply econometric regression to historical data
- Build explicit counterfactual: "What *would* have happened without railroads / without slavery?"
- Use standard economic theory as interpretive framework

**Fogel's railroad counterfactual (1964):**
```
Standard claim: Railroads were indispensable to American economic growth

Fogel's method:
  Actual 1890 US GNP
  vs.
  Counterfactual 1890 US GNP assuming best-available canal/road network

Result: Railroads added ~5% to GNP — large, but not "indispensable"
         The American economy would have been roughly the same size by 1910

Controversy: Critics said the counterfactual was too clean.
             But the method forced rigor onto a sloppy debate.
```

**Fogel's slavery work (Time on the Cross, 1974):**
- Argued Southern plantation slavery was economically efficient (high TFP)
- Separated moral question from economic efficiency question
- Triggered massive controversy and methodological debate
- Later work (Without Consent or Contract, 1989): quantified mortality, brutality

**North's institutional approach:**
- Property rights and transaction costs as drivers of growth
- Why do some institutions persist even when inefficient? (Path dependence)
- Quantified transaction sector as % of US economy (grew from 25% in 1870 → 45% by 1970)

### Narrative History — What Cliometrics Misses

| Cliometrics Strength | Narrative Strength |
|---------------------|-------------------|
| Causal identification | Mechanism detail |
| Comparability across time | Actor motivation |
| Testable hypotheses | Unique events / contingency |
| Aggregates | Local variation |
| Falsifiability | Context and meaning |

**The limits of counterfactuals:** Every counterfactual requires assumptions. "What if no Black Death?" depends on assuming everything else constant — which was never true in history. Narrative historians argue that complex systems don't permit clean isolation.

**Where narrative wins:** The origins of the Glorious Revolution 1688, the decision-making inside the Federal Reserve in 1931, the political economy of Versailles — these require document analysis, not regression.

---

## Key Datasets

The Maddison Project Database 2023 release includes historical GDP per capita and population estimates for 169 countries and aggregate regions, with the latest observations in 2022. The starting date varies by series [@maddison-project-2023].

### Maddison Project (GDP Estimates)

Angus Maddison (1926-2010) constructed GDP per capita estimates back to 1 CE. The Maddison Project (University of Groningen) has extended and revised this work.

```
MADDISON PROJECT — KEY FACTS
==============================

Unit: 2011 international dollars (purchasing power parity)
Coverage: 169 countries, 1 CE to present
Method: Mix of national accounts, wage/price series, benchmark years

KEY SERIES:
  gdppc  — GDP per capita (most cited)
  pop    — population estimates
  gdp    — total GDP

CAUTION FLAGS:
  Pre-1800 estimates: very uncertain, especially for Asia/Africa
  Comparability: PPP benchmarks change across revisions
  "GDP" before 1800 doesn't capture what GDP means today
     (subsistence agriculture, non-market production)

ACCESS: https://www.rug.nl/ggdc/historicaldevelopment/maddison/
```

**Key finding from Maddison data:**

```
WORLD GDP PER CAPITA (2011 $PPP, approximate)
==============================================

Year    World   W.Europe  China   India   USA
----    -----   --------  -----   -----   ---
1000     800      800       900    600      -
1500     870     1100      1000    600      -
1700     900     1400       900    600      -
1820     900     1700       900    600     1300
1870    1200     2300       700    500     2400
1913    1900     3700      1000    700     5300
1950    2100     4600       700    700     9300
1973    4400     9700      1700   1200    16600
2000    7700    18000      4000   2400    36000
2016   10200    23000      9300   4900    50000

THE GREAT FLATNESS: 0–1800 CE — almost no growth
THE HOCKEY STICK: post-1800, especially post-1870
THE GREAT DIVERGENCE: West accelerates; Asia stagnates or falls relative
THE GREAT RECONVERGENCE: China + India close gap post-1980
```

### Clark's Real Wage Data (England 1200-2000)

Gregory Clark constructed real wage series for English laborers using probate records, farm accounts, institutional records.

**Key finding:** English real wages doubled between 1300 and 1800 — almost entirely due to Black Death population shock. Then industrialization raised wages further but slowly until 1850s.

### Long Run Productivity Database (Penn World Tables / Conference Board)

Total Factor Productivity (TFP) series. TFP is the residual after accounting for capital and labor inputs — the "technology" term. TFP growth is what drives sustained long-run living standards improvement.

### Historical Statistics of the United States (Cambridge)

The comprehensive US historical dataset: HSUS online. Covers 1790—present. Everything from wages to tariff rates to railroad mileage.

---

## Core Analytical Frameworks

### 1. The Malthusian Trap

Before ~1800, the dominant dynamic in human economies:

```
MALTHUSIAN EQUILIBRIUM
=======================

Good harvest / Technology improvement
         |
         v
  More food → population grows
         |
         v
  Per capita income returns to subsistence
         |
         v
  Living standards stagnate

KEY MECHANISM:
  Population adjusts to resources, not vice versa
  "Positive checks": famine, disease, war reduce population
  "Preventive checks": delayed marriage, celibacy reduce birth rate
  Long-run equilibrium: subsistence wages

EVIDENCE:
  England: Black Death (1347) killed ~40% of population
           → surviving workers got substantially higher wages
           → over next century, population recovered
           → wages fell back toward pre-plague level
  China: multiple cycles of expansion/contraction
  India: similar pattern

ESCAPE CONDITIONS (why Malthus became wrong post-1800):
  1. Technology outpaced population growth
  2. Demographic transition (lower birth rates as incomes rose)
  3. Fossil fuels unlocked effectively unlimited energy
  4. Germ theory → sanitation → lower infant mortality WITHOUT
     requiring higher birth rates to compensate
```

### 2. The Great Divergence

Why did Western Europe (and its settler colonies) pull so far ahead of Asia between 1800 and 1970?

```
GREAT DIVERGENCE — COMPETING EXPLANATIONS
==========================================

GEOGRAPHY (Diamond, Pomeranz in part)
  Lucky resource endowment: Atlantic coast for trade
  Coal in accessible locations (Britain)
  Disease environment favors European settler success
  Temperate climate correlates with institutions
  CRITIQUE: Geography is destiny? Hard to falsify.

INSTITUTIONS (North, Acemoglu-Robinson)
  Secure property rights → investment → growth
  Glorious Revolution 1688: Parliament constrains Crown
  → credible commitment to repay debt
  → capital flows to England
  → industrialization financed
  "Why Nations Fail": extractive vs inclusive institutions
  CRITIQUE: What causes good institutions? (Circular)

HIGH-WAGE HYPOTHESIS (Robert Allen)
  British wages were uniquely high (coal miners, artisans)
  → Labor-saving technology was PROFITABLE in Britain
  → Spinning jenny, power loom, steam engine all
     substituted expensive labor
  → Same technology wouldn't have been adopted in India
     where labor was cheap
  EVIDENCE: Detailed wage/energy cost comparisons across
             Britain, France, Netherlands, India, China

CULTURE / PROTESTANT WORK ETHIC (Weber)
  Protestantism → saving, rational profit-seeking → capitalism
  CRITIQUE: Catholics industrialized too; timing doesn't line up
             perfectly; correlation vs causation

COLONIAL EXPLOITATION (Frank, Wallerstein, Patnaik)
  Extraction of resources from colonies funded European growth
  AND suppressed development in colonized regions
  Patnaik: estimates £45 trillion extracted from India 1765-1938
  CRITIQUE: Hard to separate trade gains from extraction;
             counterfactuals contested; some colonies saw
             infrastructure investment

POMERANZ SYNTHESIS (The Great Divergence, 2000)
  Britain and China's Yangtze Delta were roughly equivalent
  in living standards circa 1750
  Two factors explain Britain's breakaway:
  1. Coal geography: Britain's coal was near industrial centers;
     China's coal was in the northwest, far from population
  2. Atlantic colonies: provided land/resources that relieved
     Malthusian pressure, especially in food and raw materials
```

### 3. Institutional Economics

Douglass North's framework: institutions are the "rules of the game" — formal (laws, property rights, contracts) and informal (norms, culture, trust).

```
INSTITUTIONAL ECONOMICS FRAMEWORK
===================================

INSTITUTIONS
    |
    |-- Formal rules: constitutions, laws, property rights
    |-- Informal norms: culture, trust, reciprocity
    |-- Enforcement mechanisms: courts, reputation, violence
    |
    v
TRANSACTION COSTS (Coase, North)
    |
    |-- Search and information costs
    |-- Bargaining and decision costs
    |-- Policing and enforcement costs
    |
    v
ECONOMIC PERFORMANCE
    |
    |-- High transaction costs → less specialization → poverty
    |-- Low transaction costs → markets expand → growth

PATH DEPENDENCE:
  Institutions persist even when inefficient
  QWERTY keyboard: suboptimal lock-in
  Southern US slave economy: persisted because institutional
    beneficiaries had political power to block reform
  North: "The death of inefficient institutions requires
          either external shock or internal contradiction"

NATURAL STATE vs OPEN ACCESS ORDER (North, Wallis, Weingast 2009):
  Natural State: elites limit competition to generate rents;
                 violence controlled through rent distribution
  Open Access: impersonal rule of law; Schumpeterian creative
               destruction permitted; broad political access
  Transition between them: very rare, hard, path-dependent
```

---

## Periodization

```
ECONOMIC HISTORY PERIODIZATION
================================

                GDP/CAPITA TIMELINE (SCHEMATIC)
$50,000  |                                              * USA
         |                                           **
         |                                        ***
$10,000  |                                     ***    * W.Europe
         |                                  ***
         |                          * China **
$5,000   |                       ***
         |                    ***
         |                 ***
$1,000   |*************************
         |
    1000BCE  500BCE   1CE   500   1000  1500  1800  1900  2000
                                                      ^
                                            HOCKEY STICK INFLECTION


PERIODS:
  Pre-3000 BCE    Neolithic agricultural revolution
  3000-500 BCE    Bronze Age civilizations: Mesopotamia, Egypt, Indus
  500 BCE-500 CE  Classical antiquity: Greek, Roman, Han trade networks
  500-1000        Dark Ages (Europe); Islamic Golden Age; Tang Dynasty
  1000-1300       Medieval expansion: population growth, agricultural surplus
  1300-1500       Black Death shock; Commercial Revolution begins (Italy)
  1500-1700       Commercial Revolution; Columbian Exchange; price revolution
  1700-1760       Proto-industrialization; Atlantic trade matures
  1760-1840       Industrial Revolution (Britain)
  1840-1870       Railroad age; industrial capitalism spreads
  1870-1913       First globalization; gold standard; robber baron era
  1914-1945       Deglobalization; WWI; Depression; WWII
  1945-1973       Bretton Woods; Golden Age; post-war reconstruction
  1973-1991       Stagflation; monetarist turn; financialization begins
  1991-2008       Hyperglobalization; China rise; Washington Consensus
  2008-present    Financial crisis aftermath; deglobalization pressures
```

---

## Key Figures and Schools

| Figure | Dates | Contribution |
|--------|-------|-------------|
| Adam Smith | 1723-1790 | Division of labor, markets, critique of mercantilism |
| Thomas Malthus | 1766-1834 | Population trap, limits to growth |
| David Ricardo | 1772-1823 | Comparative advantage, rent theory |
| Karl Marx | 1818-1883 | Surplus value, capital accumulation, class conflict |
| Max Weber | 1864-1920 | Protestant ethic thesis, rationalization |
| John Maynard Keynes | 1883-1946 | Demand management, multiplier, animal spirits |
| Simon Kuznets | 1901-1985 | GDP accounting, Kuznets curve (inequality-growth) |
| Walt Rostow | 1916-2003 | Stages of growth (anti-Marxist teleology) |
| Robert Fogel | 1926-2013 | Cliometrics, railroads, slavery — Nobel 1993 |
| Douglass North | 1920-2015 | Institutional economics, transaction costs — Nobel 1993 |
| Angus Maddison | 1926-2010 | Long-run GDP reconstruction |
| Robert Allen | 1947— | High-wage hypothesis, Industrial Revolution |
| Kenneth Pomeranz | 1958— | Great Divergence, China-Europe comparison |
| Daron Acemoglu | 1967— | Institutions, colonial origins, Nobel 2024 |
| James Robinson | 1960— | "Why Nations Fail", inclusive vs extractive institutions |

---

## Bridges to Adjacent Fields

```
ECONOMIC HISTORY CONNECTIONS
==============================

economics/              ←→  Theory behind the history
  (micro: firm behavior, comparative advantage)
  (macro: growth models, monetary theory, Keynesianism)
  (institutional: property rights, contracts, transaction costs)

political-science/      ←→  State formation, empire, democracy-growth nexus
  (North-Wallis-Weingast: natural state → open access order)
  (war finance, fiscal-military state)
  (democratization and redistribution)

historical-geography/   ←→  Geography-development nexus (Diamond, Sachs)
  (disease environment and colonization patterns)
  (resource curse)
  (transport geography: ports, rivers, railroads)

sociology/              ←→  Weber's Protestant ethic
  (class formation, labor movements)
  (migration and diaspora trade networks)

military-history/       ←→  War as economic shock
  (creative destruction via war)
  (fiscal-military state: taxation, debt, war)
  (demobilization and conversion)

law/ (commercial law)   ←→  Contract enforcement, property rights
  (merchant law, lex mercatoria)
  (bankruptcy law evolution)
  (corporate law: joint-stock company)
```

---

## Cross-References

- `04-INDUSTRIAL-REVOLUTION.md` gives the canonical growth and productivity transition.
- `06-WORLD-WARS-DEPRESSION.md` shows macroeconomic crisis, war finance, and state capacity.
- `../economics/04-GROWTH-DEVELOPMENT.md` supplies the formal growth-theory vocabulary.

## Common Confusion Points

**Correlation vs causation in historical data.** Institutions, geography, and development all correlate. Acemoglu-Johnson-Robinson (2001) used settler mortality as an instrument for institutions — mortality determined settlement patterns, which determined institution type — to separate institutions from geography. This is the gold standard of identification in economic history. Many other results are more fragile.

**Maddison numbers are estimates, not measurements.** Pre-1800 GDP figures carry enormous uncertainty. The error bars on "China GDP 1500" could span a factor of 2. Use them for order-of-magnitude comparisons, not precise claims.

**The Malthusian framework doesn't mean nothing improved pre-1800.** Cities, trade, specialization all developed. But *sustained per capita income growth* was largely absent. A good harvest or technological improvement raised population, not wages, within a generation or two.

**Great Divergence ≠ "West was always ahead."** As late as 1750, Chinese and Indian economies were comparable in total size to European economies. The divergence is specifically an 1800-1970 phenomenon. In total GDP (not per capita), China was the world's largest economy for most of recorded history until ~1890.

**Cliometrics proved the South's slavery was economically efficient — not that it was desirable or inevitable.** Fogel was explicit on this separation. The efficiency finding made the slavery debate harder, not easier, to dismiss with simple economic arguments. That was the point.

---

## Decision Cheat Sheet — Which Framework When

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| A long-run growth comparison | Use Maddison-style GDP/population series, growth accounting, sectoral productivity, and uncertainty ranges. | Pre-modern GDP is a reconstruction, not a direct measurement. |
| Why industrialization happened in one place first | Compare wages, energy cost, coal location, institutions, empire/trade, skills, and capital markets. | No single-cause theory explains all timing and geography. |
| A geography claim | Examine disease ecology, crops, navigability, coal/minerals, transport cost, and political adaptation. | Geography constrains options; it does not mechanically determine outcomes. |
| A colonialism/extraction claim | Separate coercion, fiscal drain, terms of trade, forced labor, legal institutions, and counterfactual baseline. | Drain estimates are sensitive to interest rates, prices, and assumptions about alternatives. |
| A crisis or depression claim | Track credit expansion, asset prices, gold/exchange-rate regime, policy response, and balance-sheet effects. | Monetary, financial, and real-sector explanations often interact. |
| Institutional persistence | Look for property rights, state capacity, legal enforcement, elite incentives, and path dependence. | Institutions are endogenous; avoid treating them as magic exogenous causes. |
| Convergence/divergence | Compare initial income, human capital, technology adoption, trade access, demographics, and policy regimes. | Total GDP and per-capita GDP answer different questions. |

See also [Trade Fairs and Industrial Exhibitions](10-TRADE-FAIRS-INDUSTRIAL-EXHIBITIONS.md).

See also [The Great Inflation in the United States](GREAT-INFLATION-IN-THE-UNITED-STATES.md).
