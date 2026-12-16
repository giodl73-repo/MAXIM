---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 06-AGING.md or promote .proof/backfill/sources/demography/proof-source/06-AGING.source.md after review"
proof_original: "06-AGING.md"
proof_repair_command: "proof backfill 06-AGING.md --output-source .proof/backfill/sources/demography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:demography:aging
kind: guide
module: demography
section: demography
title: Population Aging
status: source-custody
source_custody: partial
current_path: demography/06-AGING.md
canonical_path: demography/06-AGING.md
backsource_ids: [proof-backfill:demography:06-aging, git-history:demography:06-aging]
concepts: [aging]
root_concepts: [aging]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Population Aging

## The Big Picture

Sustained declines in fertility reduce the relative share of younger
age groups, and better survival to older ages increases the relative
share at older ages. Both changes contribute to population ageing
[@unWpp2024Summary, Figure 1.8].

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    GLOBAL POPULATION AGING                                  │
│                                                                             │
│  Share of population aged 65+:                                              │
│                                                                             │
│  2000: Japan 17%, Germany 16%, Italy 18%, US 12%, World 7%                  │
│  2023: Japan 29%, Germany 22%, Italy 24%, US 17%, World 10%                 │
│  2050: Japan 38%, Germany 31%, Italy 36%, US 22%, World 16%                 │
│                                                                             │
│  DRIVER 1: Fertility decline → fewer young → older age structure            │
│  DRIVER 2: Mortality decline → longer lives → more elderly                  │
│  (Fertility decline is the PRIMARY driver of aging — not mortality)         │
│                                                                             │
│  DOUBLE AGING:                                                              │
│  Within the elderly population, the oldest-old (85+) is fastest-growing     │
│  segment due to improved survival at advanced ages.                         │
│  US 2020: 6.5M aged 85+; 2050 projected: 14.4M                              │
│  France has the world's oldest confirmed person ever (Calment, 122 yrs)     │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Dependency Ratios

```
OLD-AGE DEPENDENCY RATIO (OADR):
  OADR = (Population 65+) / (Population 15-64) × 100
  Interpretation: elderly per 100 working-age adults

### OADR Country Reference (2023, approximate)

| Country | OADR (elderly per 100 working-age) | Note |
|---|---|---|
| Japan | 51 | Highest globally; super-aging society |
| Italy | 38 | |
| Germany | 36 | |
| UK | 30 | |
| US | 27 | 1960: 17 → 2000: 21 → 2023: 27 → 2050 (proj.): 39 |
| China | 21 | Rising rapidly; one-child cohort aging |
| Brazil | 14 | |
| India | 11 | Young age structure; dividend window still open |
| Nigeria | 6 | Lowest among large countries; very young population |

YOUTH DEPENDENCY RATIO (YDR):
  YDR = (Population 0-14) / (Population 15-64) × 100

  High-fertility countries: YDR ≈ 80-90 (Sub-Saharan Africa)
  Low-fertility countries: YDR ≈ 20-25

TOTAL DEPENDENCY RATIO (TDR):
  TDR = OADR + YDR = (Population 0-14 + 65+) / (Population 15-64) × 100

  Countries early in transition: TDR dominated by YDR
  Countries post-transition: TDR increasingly dominated by OADR

  DEMOGRAPHIC WINDOW: period when both OADR and YDR are low
  → minimum TDR → most favorable for savings and investment
  → This is the demographic dividend opportunity (see 09-DEMOGRAPHIC-DIVIDEND)

SUPPORT RATIO:
  Inverse of TDR: working-age per dependent.
  More economically interpretable than dependency ratio.
  Support ratio = (Working-age population) / (Total dependents)
```

## Limitations of Dependency Ratios

The conventional OADR uses crude chronological age cutoffs. These are increasingly misleading:

```
PROBLEMS WITH CONVENTIONAL OADR:

1. AGE 65 IS ARBITRARY:
   Bismarck set pension age at 70 (later 65) in 1889 when German LE was ~40.
   Today, a 65-year-old in a rich country has ~19 more years of life expectancy
   and often full cognitive and physical capacity.

2. LABOR FORCE PARTICIPATION VARIES:
   Many people "retire" before 65 (early retirement incentives).
   Many work past 65 (self-employed professionals, poor health insurance).
   Actual economic contributions matter more than age.

3. HEALTH STATUS CHANGING:
   Today's 75-year-old is healthier than 75-year-old was in 1990.
   Rowe & Kahn "successful aging": active, engaged, cognitively intact.

ALTERNATIVE MEASURES:
  Prospective age: "prospective age 65" = age at which remaining life expectancy
    equals 15 years. This ages with mortality improvements.
    If LE improves by 5 years, prospective age 65 shifts to chronological 70.

  Economic support ratio: actual hours worked / actual consumption by age
    (National Transfer Accounts methodology — Mason & Lee)
    Captures both consumption behavior and labor force behavior.
    More accurate than demographic ratios.

  EXAMPLE: US economic support ratio falling slower than OADR suggests
  because older workers working longer and being more productive.
```

## Social Security Sustainability

The PAYG sustainability equation τ = (b/W) × (R/E) is a shared resource pool provisioning model: the tax rate τ is the utilization rate, R/E is the load factor (beneficiaries per contributor), and b/W is the service level (benefit per dollar of wage). As aging increases R/E, the system faces the same options as any overloaded service: raise the capacity cost (τ), reduce the service level (b/W), or add contributors (increase E through immigration or higher employment rates). The only structural difference from queuing theory is that the demand side (R) is driven by demographic dynamics on a 70-year lag, not a Poisson arrival process.

```
PAY-AS-YOU-GO (PAYG) PENSION SYSTEM:
  Current workers pay taxes → fund current retirees' benefits.
  No actual investment fund; an inter-generational transfer.
  Sustainability equation:
  Total benefits = Total contributions
  b × R = τ × W × E
  where:
    b = average benefit per retiree
    R = number of retirees
    τ = payroll tax rate
    W = average wage per worker
    E = number of employed workers

  Rearranged:
  τ = (b/W) × (R/E)
    = (benefit replacement rate) × (dependency ratio in workers)

  To maintain solvency with rising R/E:
  → Raise τ (higher taxes)
  → Lower b/W (lower replacement rate → benefit cuts)
  → Raise retirement age (reduce R, increase E)
  → Allow immigration (increase E)
  → Raise employment rate (increase E)
  → Allow higher wages (increase W → more taxes same rate)

SOCIAL SECURITY IN THE US:
  Old-Age, Survivors, and Disability Insurance (OASDI)
  Funded by 12.4% payroll tax (split employer/employee)
  Trust Fund: surplus accumulated when OADR was low
  Depletion projected: ~2033 (OASDI trustees 2023 report)
  At depletion: incoming taxes fund ~77% of benefits (not zero)
  Fix: 25% benefit cut OR 25% payroll tax increase (or combination)

FUNDED (CAPITALIZED) SYSTEMS:
  Workers save into individual accounts.
  Benefits based on accumulated assets and returns.
  Examples: Chile (privatized 1981), Singapore (CPF), Netherlands (occupational)
  Pros: less exposed to demographic change; builds national savings
  Cons: market risk, transition cost (funding old pay-as-you-go while funding new),
    intergenerational equity issues, management fees
  Hybrid systems (NDC — Notional Defined Contribution): most reforms moving here
```

## Healthy Aging and Active Aging

```
HEALTHY AGING FRAMEWORK (WHO 2015 World Report on Ageing):
  Core concept: functional ability (capacity to do what one has reason to value)
  = intrinsic capacity × environment
  Intrinsic capacity: physical, cognitive, psychological dimensions
  Environment: built, social, policy environment that can compensate decline

  COMPRESSION OF MORBIDITY (Fries 1980 — see also 03-MORTALITY):
  Goal: compress the period of disability/morbidity near end of life
  Healthy behaviors (exercise, diet, no smoking, moderate alcohol, social engagement)
  → delay onset of chronic disease → shorter disability period per life

  EVIDENCE ON AGING INTERVENTIONS:
  Physical activity: most evidence-based intervention for healthy aging
    → prevents CVD, diabetes, osteoporosis, falls, cognitive decline, depression
    → even modest activity (150 min/wk moderate) significantly beneficial
  Cognitive engagement: higher cognitive reserve → delayed dementia onset
    Education, lifelong learning, social engagement all protective
  Falls prevention: multifactorial interventions reduce falls by 20-30%
    (exercise programs, medication review, home hazard assessment, vitamin D)

DEMENTIA BURDEN:
  55M people globally with dementia (2020); 10M new cases/year
  Alzheimer's: ~60-70% of dementia
  Cost: ~$1.3T/year globally (2019; higher than cancer)
  No disease-modifying treatment available (as of 2024, lecanemab approved
    for early Alzheimer's — modest effect, very high cost)
  Primary prevention: address modifiable risk factors (hearing loss, depression,
    social isolation, physical inactivity, diabetes, hypertension)
  Lancet Commission (2020): 40% of dementia potentially preventable
    through modifiable risk factors
```

## Fiscal Implications of Aging

```
AGING AND GOVERNMENT SPENDING:
  Age-related spending as % GDP (OECD average):
    Pensions:    ~8% GDP
    Health care: ~7% GDP
    Long-term care: ~1.5% GDP
  Combined: ~16.5% GDP; projected to rise 3-4% GDP by 2060

  JAPAN CASE STUDY:
    National debt: ~260% of GDP (highest among major economies)
    Social security spending: ~23% of government expenditure
    Rising long-term care costs as super-aging society (>30% aged 65+)
    Strategies: extend working age, increase female labor force participation,
    immigration (limited historically), productivity growth

  GENERATIONAL ACCOUNTING:
    Method: compute lifetime taxes - benefits for each birth cohort
    Compare to assess generational equity
    Finding in aging societies: younger cohorts face larger net lifetime fiscal burden
    (pay into system that funds large elderly cohort; won't receive same benefits)

LONG-TERM CARE:
  Services for people unable to perform basic activities of daily living (ADLs)
  ADLs: bathing, dressing, eating, transferring, continence, toileting
  IADLs: managing finances, housework, medication management

  Care options:
    Home-based (preferred by most elderly): paid caregivers, family caregivers
    Community day programs
    Assisted living facilities
    Nursing home/residential care (highest care needs)

  GENDER ASYMMETRY:
    Women constitute 65% of caregivers for older adults
    Women also constitute 70% of long-term care recipients (live longer)
    Long-term care "crisis" is fundamentally a women's labor issue
```

## Cross-References

| To deepen... | See |
|---|---|
| Transition mechanics behind aging populations | `demography/05-DEMOGRAPHIC-TRANSITION.md` |
| Migration offsets and labor-force composition | `demography/04-MIGRATION.md` |
| Chronic disease burden in older populations | `public-health/05-CHRONIC-DISEASE.md` |

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Aging burden | OADR: population 65+ divided by population 15-64 | OADR is crude; actual burden depends on labor force, health, benefits, and productivity. |
| Pension sustainability | Contribution rate, replacement rate, retirees/employees ratio | Fiscal pressure is institutional, not just demographic. |
| Reform options | Retirement age, employment rates, immigration, benefit formulas | Immigration slows aging but rarely reverses it at rich-country scale. |
| Healthy life expectancy | Activity, fall prevention, CVD risk, and disability compression | Longer life only helps fiscally if healthy/working years also expand. |
| Dementia burden | Prevalence, incidence, cost, and caregiver capacity | Future burden depends on age structure and prevention/treatment trajectories. |
| Cross-national aging | Percent 65+, support ratios, pension spending, health costs | Countries with similar age structures can have very different fiscal outcomes. |
| Demographic dividend window | Minimum total dependency ratio and working-age share | A window is opportunity, not automatic growth. |

## Common Confusion Points

**Aging is primarily caused by low fertility, not improved longevity**: Doubling survival in old age has a much smaller effect on age structure than halving fertility. Intuition: a smaller cohort of young people created by low birth rates shifts the mean upward more than longer survival. Keyfitz (1968) showed this formally: fertility decline is by far the dominant driver of population aging.

**OADR and actual fiscal burden are weakly correlated**: Actual pension/healthcare costs depend on retirement age (not age 65), health status, coverage rates, benefit levels, and productivity growth. Two countries with the same OADR can have very different fiscal pressures. Japan's per-capita healthcare spending is ~$4,700 (much lower than US $12,000) despite far older age structure.

**Conventional OADR is increasingly misleading**: Age 65 was meaningful in 1935; less so today. A prospective or economic support ratio corrected for actual labor force behavior and health status gives a more accurate picture of actual support burden.

**Immigration can slow aging but not reverse it**: Adding immigrants temporarily reduces OADR if migrants are working-age. But immigrants also age and their children may be smaller families. The aging effect is merely delayed, not eliminated. Only sustained high-fertility immigration with multigenerational below-replacement fertility can reverse aging — demographically implausible at required scale for most rich countries.

See also [Pension Systems](../economics/06-PENSION-SYSTEMS.md).
