---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 08-HEALTH-POLICY.md or promote .proof/backfill/sources/public-health/proof-source/08-HEALTH-POLICY.source.md after review"
proof_original: "08-HEALTH-POLICY.md"
proof_repair_command: "proof backfill 08-HEALTH-POLICY.md --output-source .proof/backfill/sources/public-health/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:public-health:health-policy
kind: guide
module: public-health
section: public-health
title: Health Policy
status: source-custody
source_custody: partial
current_path: public-health/08-HEALTH-POLICY.md
canonical_path: public-health/08-HEALTH-POLICY.md
backsource_ids: [proof-backfill:public-health:08-health-policy, git-history:public-health:08-health-policy]
concepts: [health, policy]
root_concepts: [health, policy]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Health Policy

## The Big Picture

The CDC policy analysis framework evaluates options by health impact, feasibility, and economic and budgetary consequences [@public-health-source-08].

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HEALTH SYSTEM ARCHETYPES                                 │
│                                                                             │
│  BISMARCK MODEL         BEVERIDGE MODEL      OUT-OF-POCKET        MIXED     │
│  (Social insurance)     (National service)   (Market)             (Hybrid)  │
│                                                                             │
│  ┌─────────────────┐    ┌─────────────────┐  ┌─────────────────┐  ┌───────┐ │
│  │Employer+employee│    │  Government     │  │  Individual     │  │Multi  │  │
│  │payroll taxes    │    │  tax-funded     │  │  pays at point  │  │payer  │  │
│  │→ insurance funds│    │  → government   │  │  of service     │  │system │  │
│  │ (Krankenkassen) │    │  owns providers │  │                 │  │       │  │
│  └────────┬────────┘    └────────┬────────┘  └────────┬────────┘  └───┬───┘  │
│           │                     │                    │              │       │
│  Germany  │          UK (NHS)   │     LMICs (most)  │    US       │       │
│  France   │          Canada¹    │     India (private)│    Japan²   │       │
│  Japan²   │          Scandinavia│     Southeast Asia │    South    │       │
│                                                      │    Korea²   │       │
│  ¹Canada: insurance public, delivery mostly private                          │
│  ²Japan/South Korea: Bismarck + social solidarity + some government delivery │
└─────────────────────────────────────────────────────────────────────────────┘
```

## The Four Health System Functions (WHO Framework)

```
STEWARDSHIP:      Policy setting, regulation, oversight
                  "Setting the rules of the game"
                  Government / ministry of health primary role

FINANCING:        Revenue collection, pooling, purchasing
                  Pre-payment + risk pooling = insurance logic
                  Higher pooling → greater risk protection

RESOURCE          Workforce, infrastructure, medicines, equipment
GENERATION:       Medical education, hospital construction, supply chain

SERVICE           Preventive, curative, rehabilitative, palliative
DELIVERY:         Primary care, specialist, hospital, community

GOALS:
  Health improvement (population health status)
  Responsiveness (patient experience, dignity, choice)
  Financial protection (catastrophic expenditure avoidance)
  Fairness in financing (progressive vs. regressive)
  Efficiency (cost per health unit)
```

## Bismarck Model — Social Health Insurance

```
BISMARCK MODEL MECHANICS:

  Employers + Employees → mandatory payroll contributions →
  → Insurance funds (non-profit "sickness funds") →
  → Negotiate rates with independent providers → Care delivered

  KEY FEATURES:
  - Multi-payer (many competing/regulated funds)
  - Risk equalization required: funds covering sicker populations get transfers
  - Employment-based enrollment: coverage tied to work status
  - Weakness: What about unemployed, elderly, self-employed?
    → Government subsidizes: Germany has ~90% of population via SHI;
      Beihilfe (civil servants), PKV (private) cover rest

  EXAMPLES:
  Germany:    ~100 statutory health insurance (GKV) funds; premium ~14.6% of wage
  France:     Assurance Maladie; co-payments + mutuelles (supplemental insurance)
  Netherlands: Regulated competition among insurers; individual mandate
  Belgium:    Mutualities (sickness funds) with tight regulation
  Japan:      Employment-based insurance + National Health Insurance for non-employed

  GERMANY SPENDING: ~12.8% GDP on health; high by EU standards
  QUALITY: Generally very good; some concerns about prevention/primary care
```

## Beveridge Model — National Health Service

```
BEVERIDGE MODEL MECHANICS:

  Government taxes → single payer (government) →
  → Government-employed clinicians in government-owned facilities → Care

  KEY FEATURES:
  - Single-payer, single-provider
  - Universal coverage by citizenship/residence
  - Global budgets for hospitals (block funding)
  - GP gatekeeping to control specialist/hospital access
  - Strength: universal, low administrative cost, strong equity
  - Weakness: waiting times, underfunding → "rationing" debates,
    limited patient choice, political vulnerability (budget cuts)

  UK NHS:
    Founded 1948 (Aneurin Bevan); "free at point of use" principle
    Spending: ~10.2% GDP; GP contracts with NHS (independent contractor model)
    NICE (National Institute for Health and Care Excellence):
      Conducts cost-effectiveness analysis; publishes technology appraisals
      £20,000-30,000/QALY threshold for routine coverage decisions
      Very influential model — adopted globally for HTA
    Waiting time issues: long waits for elective surgery, GP access

  CANADA:
    Medicare: universal hospital + physician coverage; provincial administration
    Physicians: private independent; hospitals: non-profit
    No coverage: drugs, dentistry, long-term care (political failure)
    Spending: ~11.5% GDP; wait times major issue

  SCANDINAVIA:
    Decentralized NHS models; regional/municipal administration
    High spending (Sweden: ~11%), high outcomes, low inequality
    Strong primary care; tight integration of health and social care
```

## US Health System — Mixed/Hybrid

```
US HEALTH SYSTEM STRUCTURE:

  EMPLOYER-SPONSORED INSURANCE (ESI):
    ~159M people. Employers purchase insurance; employees share premium.
    Tax-exempt: largest federal health subsidy (~$300B/year foregone tax).
    Fragmented: ~900 commercial insurers.

  MEDICARE:
    Age 65+, disabled, ESRD. ~65M enrollees.
    Part A: Hospital (financed by payroll tax)
    Part B: Physician/outpatient (premiums + general revenue)
    Part C: Medicare Advantage (private plans under Medicare contract)
    Part D: Prescription drugs (2003 addition, subsidized)

  MEDICAID:
    Low-income. Joint federal-state. ~90M enrollees.
    ACA expanded eligibility to 138% FPL → 38 states expanded
    12 states have not expanded (primarily South) → coverage gap

  ACA (AFFORDABLE CARE ACT, 2010):
    Individual mandate, insurance exchanges, Medicaid expansion
    Coverage: ~20M newly insured; uninsured rate fell from ~16% to ~8%
    Exchanges (Marketplace): subsidized premiums for 100-400% FPL
    Prohibition on pre-existing condition exclusions

  UNINSURED: ~25-27M people (8%)

US SPENDING:
  ~17.3% GDP (2021) — far exceeding other wealthy nations
  Peer-country average: ~10-12% GDP
  Per capita: ~$12,000/year vs. ~$6,000 UK, ~$5,000 Germany
  Outcomes: life expectancy below OECD average (78.9 yr vs. 81.1 yr)
  "High cost, average quality, poor equity"

REASONS FOR HIGH US SPENDING:
  Administrative complexity: 25-30% of hospital revenue on billing/admin
  Provider market power: consolidation → price increases not offset by quality
  Drug prices: no government negotiation (until IRA 2022, partial)
  Fee-for-service incentives: volume > value
  Litigation costs: defensive medicine
  Fragmentation: care coordination failures → expensive readmissions
```

## Universal Health Coverage (UHC)

```
UHC CUBE (WHO three dimensions):
  ┌─────────────────────────────────────────────────────────┐
  │           ↑ WHO IS COVERED?                             │
  │           │  (population coverage)                      │
  │           │                                             │
  │   ────────┼──────────────→ WHICH SERVICES?              │
  │           │                (service coverage)           │
  │           │                                             │
  │           └──── WHAT COSTS? (financial protection)      │
  │                 (out-of-pocket cap)                     │
  └─────────────────────────────────────────────────────────┘

  SDG Target 3.8: Achieve UHC including financial risk protection,
  access to quality essential services, access to medicines and vaccines

UHC SERVICE INDEX (WHO/World Bank):
  Scale 0-100 measuring 14 tracer indicators
  (family planning, ANC, immunization, HIV treatment, TB treatment,
   sanitation access, IHD treatment, diabetes treatment, etc.)
  Global average: 68 (2019)
  Range: 26 (South Sudan) to 90+ (Japan, Canada, Singapore)

FINANCIAL PROTECTION:
  Catastrophic health expenditure: OOP > 10% of total household consumption
    Currently ~12% of global population faces catastrophic expenditure
  Impoverishment: OOP costs push household below poverty line
    ~100M people pushed into extreme poverty by health costs annually

ESSENTIAL MEDICINES:
  WHO Essential Medicines List: ~479 medicines; updated every 2 years
  Access gap: ~2B people lack access to essential medicines
  Primary reason: cost, not availability (generics + financing)
```

## Health Financing Concepts

```
REVENUE COLLECTION METHODS:
  General taxation:     Progressive; pooled; political competition
  Payroll tax:          Flat % on wages; employment-contingent
  Premiums:             Regressive if flat; risk-rated is worst for equity
  Out-of-pocket (OOP):  Most regressive; creates utilization barriers
  External aid:         Unsustainable; donor-controlled

  Best for equity: general tax > payroll > premiums > OOP

RISK POOLING:
  Principle: pool large number of individuals → statistical averaging
  → no single person faces catastrophic individual risk
  Larger pool + more diverse risk profile → more effective insurance

  Community rating: everyone pays same premium regardless of health status
  Risk adjustment: adjust payments to insurers based on enrollee risk
  Without risk adjustment: "cream skimming" — insurers select healthy patients

GLOBAL HEALTH FINANCING TRENDS:
  Domestic resources: rising in MICs (income growth → fiscal space)
  Development assistance for health (DAH): ~$44B/year (2019 pre-COVID)
  Out-of-pocket: still >40% of health spending in low-income countries
  Social health insurance: expanding in many LMICs (Rwanda, Ghana, Indonesia)
  Ethiopia, Rwanda, Bangladesh: expanded coverage through community-based SHI
```

## Health Technology Assessment (HTA)

```
HTA: systematic evaluation of technologies for coverage decisions
  Technology = drugs, devices, procedures, programs

COST-EFFECTIVENESS ANALYSIS:
  ICER = (Cost_new − Cost_old) / (Effect_new − Effect_old)
  Units: $/QALY (or $/DALY averted)
  Threshold: if ICER < willingness-to-pay threshold → adopt

  NICE (UK) threshold: £20,000-30,000/QALY (~$25,000-40,000)
  WHO guidance: use 1-3× GDP per capita as threshold
  US: no official threshold; cost-effectiveness rarely used in formulary decisions

  EXAMPLE:
    New cancer drug: cost +$120,000/year, gains 0.5 QALYs
    ICER = $120,000 / 0.5 = $240,000/QALY → above most thresholds

  BUDGET IMPACT vs. COST-EFFECTIVENESS:
    A drug can be cost-effective but have large budget impact
    (e.g., effective drug for common disease). Both matter for coverage.
```

## Systems Thinking Bridges

| Health policy concept | Systems / CS analogue |
|---|---|
| Bismarck model (multi-payer social insurance) | Federated identity / multi-tenant SaaS: many competing insurance funds (like tenants) operate under common regulatory constraints; risk equalization (transfers between funds) is load balancing across tenants to prevent adverse selection concentration |
| Beveridge model (single-payer, government provider) | Single-tenant centralized service: one operator owns the infrastructure (hospitals), provides the service (clinical care), and sets prices through global budgets — high consistency, lower administrative overhead, but single point of failure for funding and reform |
| US multi-payer hybrid | Microservices with heterogeneous contracts: ESI, Medicare, Medicaid, and individual market each have separate financing and delivery rules; administrative overhead arises from interface proliferation (billing codes, prior authorization, formularies) across incompatible systems |
| Risk pooling (larger pool → more stable insurance) | Statistical averaging in reliability: a single server pool has lower variance in load than many small pools; insurance works the same way — variance in individual health costs averages down with pool size, making per-capita cost more predictable |
| Risk adjustment (pay sicker-population plans more) | Normalized SLO credits: adjust the benchmark based on the difficulty of the workload, not just the raw outcome; without adjustment, insurers are incentivized to select healthier (easier) patients the same as a service team is incentivized to take only easy-to-meet SLAs |
| HTA / ICER (cost per QALY) | ROI analysis with standardized units: ICER converts heterogeneous clinical outcomes to a common currency (QALYs) enabling comparison across completely different interventions — the same purpose as normalizing engineering investments to cost-per-availability-nines |
| UHC cube (who × what services × financial protection) | Service coverage specification: three independent dimensions of coverage policy that can be tuned independently; a country can have 100% population coverage for a narrow benefit package with poor financial protection — the tradeoffs between dimensions are explicit policy choices, not technical constraints |
| PAYG pension sustainability equation τ = (b/W) × (R/E) | Shared resource pool provisioning: the tax rate τ is the utilization rate of a shared pool; the pool serves R retirees drawn from E workers; the ratio R/E is the load factor; as aging increases R/E, the system must either increase τ (raise capacity cost), decrease b/W (reduce service level), or increase E (add contributors) — standard capacity planning arithmetic |

## Cross-References

| To deepen... | See |
|---|---|
| Global-health governance and aid architecture | `public-health/07-GLOBAL-HEALTH.md` |
| Measuring health-system outcomes | `public-health/10-HEALTH-METRICS.md` |
| Institutional cooperation theory | `international-relations/06-INTERNATIONAL-INSTITUTIONS.md` |

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Universal-coverage expansion | UHC cube: population, service, and cost coverage | UHC is a goal; financing/delivery architecture varies widely. |
| Financing mechanism choice | Tax, payroll, premiums, and out-of-pocket equity gradient | Equity, political feasibility, and administrative capacity trade off. |
| New-drug coverage | HTA/ICER against willingness-to-pay thresholds | Cost-effectiveness can conflict with severity and equity priorities. |
| US system comparison | Spending share, outcomes, access, equity, and prices | US exceptionalism is mostly cost/pricing, not uniformly worse outcomes. |
| US spending drivers | Administrative overhead, consolidation, prices, and weak negotiation | Utilization alone does not explain the spending gap. |
| Catastrophic spending protection | Pre-payment, pooling, benefit design, and caps | Insurance expansion without cost control can still leave affordability gaps. |
| Low-income country health financing | DAH, domestic resource mobilization, and SHI development | Donor financing can save lives while weakening long-term system ownership. |

## Common Confusion Points

**Canada is not Beveridge**: Canada has Beveridge financing (public single-payer insurance) but delivery is mostly private — physicians are independent contractors, hospitals are mostly non-profit but not government-owned. The UK's NHS is more purely Beveridge (government employs most clinicians, owns most hospitals).

**Medicare ≠ Medicaid**: Medicare = age/disability-based federal program. Medicaid = income-based state-federal program. Both created in 1965 (Great Society). Confusion is common in US public discourse.

**UHC ≠ socialized medicine**: UHC is the goal (all people receive needed health services without financial hardship). How to achieve it is a policy choice: could be Bismarck (multi-payer insurance), Beveridge (NHS), or regulated mixed system. Singapore achieves near-UHC through mandatory savings accounts (Medisave) + catastrophic insurance — a different model entirely.

**Efficiency vs. equity in health policy**: Cost-effectiveness analysis maximizes aggregate health per dollar — which can conflict with equity if optimal programs favor lower-risk/lower-cost populations. A $20,000/QALY program for young adults > $20,000/QALY program for elderly on pure ICER grounds but this may violate equity principles. NICE uses severity weighting; some analysts add equity weights to DALYs.


## Further reading in MAXIM

- [Long-Term Care Financing and Family Support](11-LONG-TERM-CARE-FINANCING-FAMILY-SUPPORT.md)
