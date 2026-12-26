---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/statistics-applied/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:overview
kind: guide
module: statistics-applied
section: statistics-applied
title: Applied Statistics - Overview
status: source-custody
source_custody: partial
current_path: statistics-applied/00-OVERVIEW.md
canonical_path: statistics-applied/00-OVERVIEW.md
backsource_ids: [proof-backfill:statistics-applied:00-overview, git-history:statistics-applied:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Applied Statistics — Overview

Continue with [Survey Sampling and Nonresponse](06-SURVEY-SAMPLING.md) for a worked example.

## The Landscape

```
+------------------------------------------------------------------+
|              APPLIED STATISTICS: WHAT YOU'RE REALLY DOING        |
|                                                                  |
|  THE FUNDAMENTAL QUESTION HIERARCHY (Pearl's Ladder):            |
|  Rung 1 — ASSOCIATION: P(Y | X)                                  |
|    "What do I see?" — observational data, correlations           |
|    Requires observations of the relevant variables               |
|                                                                  |
|  Rung 2 — INTERVENTION: P(Y | do(X))                             |
|    "What happens if I act?" — identify via study design or       |
|    causal assumptions appropriate to the intervention            |
|                                                                  |
|  Rung 3 — COUNTERFACTUAL: P(Y_x=1 | X=0)                         |
|    "What would have happened?" — individual-level causal effects |
|    Requires structural causal model (SCM), not just distribution |
|                                                                  |
|  OBSERVATIONAL DATA LIVES ON RUNG 1.                             |
|  Getting rung 2 from rung 1 requires an identification strategy. |
+------------------------------------------------------------------+
```

Pearl's hierarchy distinguishes information from observation, interventions,
and counterfactual questions. [@pearl2019causal, §2]

---

## Frequentist vs Bayesian Frameworks

```
FREQUENTIST (Neyman-Pearson + Fisher):

PHILOSOPHICAL STANCE:
  Parameters (θ) are FIXED but unknown constants
  Data (X) is RANDOM — different samples would give different X
  Probability = long-run frequency of events

CONFIDENCE INTERVAL (misunderstood):
  "95% CI" means:
  If we repeated this procedure on 100 different samples from the same population,
  ~95 of those CIs would contain the true parameter
  It does NOT mean: "95% probability the true value is in THIS interval"
  → The true value is fixed; it either is or isn't in the interval
  → The procedure has 95% coverage; any single CI is not "95% probable"

P-VALUE (misunderstood):
  p = P(test statistic at least as extreme as observed | null model)
  IT IS NOT:
  • P(H₀ is true given data) — that would be Bayesian
  • P(effect is real)
  • Probability the result is "due to chance"
  → p measures tail probability under the specified null model

NEYMAN-PEARSON vs FISHER:
  Fisher: p-value as measure of evidence against H₀ (continuous measure)
  Neyman-Pearson: binary decision rule (accept/reject H₀) with fixed α, β
  A prespecified threshold can define a testing procedure. A decision about
  scientific or practical importance also requires context and uncertainty.

+------------------+---------------------------------------------+
| FREQUENTIST WINS | Regulatory/confirmatory settings (FDA, ICH) |
|                  | Type I error control pre-specified          |
|                  | Repeated-use procedures (quality control)   |
+------------------+---------------------------------------------+

BAYESIAN:

PHILOSOPHICAL STANCE:
  Parameters (θ) have probability distributions (degree-of-belief)
  Prior p(θ): belief about θ before seeing data
  Likelihood p(X|θ): probability of data given parameter
  Posterior p(θ|X) ∝ p(X|θ) × p(θ): updated belief after data

  BAYES' THEOREM:
  p(θ|X) = [p(X|θ) × p(θ)] / p(X)
  Posterior ∝ Likelihood × Prior

CREDIBLE INTERVAL:
  "95% credible interval" means:
  Given the data and prior, there is 95% probability that θ is in this range
  → This IS the statement people mistakenly attribute to frequentist CIs
  → Genuine probability statement about the parameter (given prior + data)

+------------------+---------------------------------------------+
| BAYESIAN WINS    | Decision under uncertainty / utility        |
|                  | Hierarchical models (partial pooling)       |
|                  | Sequential updating (clinical adaptive)     |
|                  | Small samples + domain knowledge            |
|                  | Communicating uncertainty to stakeholders   |
+------------------+---------------------------------------------+
```

---

## Estimands (ICH E9(R1))

ICH E9(R1) defines a clinical trial estimand through five attributes: the
treatment conditions, target population, outcome variable, handling of
intercurrent events, and population-level summary. The strategies below
address the intercurrent-event attribute. [@ich2021estimands, Appendix A.3.2–A.3.3]

```
THE ESTIMAND FRAMEWORK:

Problem: "average treatment effect" sounds unambiguous but isn't.
What population? What happens to intercurrent events?
(Intercurrent events: events after randomization that affect interpretation)

ESTIMAND = the treatment effect you actually want to estimate
ESTIMATOR = the statistical procedure used to estimate it
ESTIMATE = the specific number from that analysis

FIVE STRATEGIES FOR INTERCURRENT EVENTS (ICH E9(R1)):

  1. TREATMENT POLICY:
     Ignore the intercurrent event; analyze all outcomes regardless
     Example: patient switches to rescue medication → include their outcome anyway
     "What is the effect of being assigned treatment X, regardless of what else happens?"

  2. HYPOTHETICAL:
     What if the intercurrent event had not occurred?
     Example: what if no one had discontinued? (counterfactual)
     Requires assumptions about counterfactual outcomes

  3. COMPOSITE:
     Intercurrent event IS part of the outcome
     Example: discontinuation = treatment failure → count as bad outcome
     Requires clinical judgment about what "failure" means

  4. WHILE ON TREATMENT:
     Outcome is only the period while on assigned treatment
     Example: analyze only on-treatment days

  5. PRINCIPAL STRATUM:
     Restrict to subgroup of patients who would not have had the intercurrent event
     Example: complier average causal effect (CACE)

WHY ESTIMANDS MATTER:
  Study A: "treatment reduces pain" (while-on-treatment estimand)
  Study B: "treatment reduces pain" (treatment policy estimand)
  Same trial, different answer, for legitimate reasons
  → Meta-analysis combining them is problematic
  → Pre-specify the estimand before collecting data
```

---

## Identification vs Estimation

```
IDENTIFICATION:
  Question: CAN the causal effect be recovered from observational data in principle?
  (Before thinking about sample size or statistics)

  Requires: assumptions about the data-generating process (the causal structure)
  Tool: DAG (Directed Acyclic Graph) — draw the causal structure

  Example:
  Q: Does education cause higher wages?
  DAG: Education ← Ability → Wages; Education → Wages
  Problem: Ability is an unobserved confounder (Ability → both Education and Wages)
  → OLS of Wage ~ Education is BIASED (education picks up ability effect)
  → Need: instrument for education (affects education but not wages directly)
  → Or: control for ability (but it's unobserved)

  Identification strategies: RCT, IV, RDD, DiD, Synthetic Control
  Each relies on a different set of assumptions
  Assess assumptions with study design, domain knowledge, and diagnostics
  where applicable. Diagnostics may reveal failures without proving identification.

ESTIMATION:
  Given identified causal effect, how to estimate it efficiently?
  OLS, IV, IPW, doubly-robust estimators, machine learning (DML)
  Finite-sample concerns: variance, bias-variance tradeoff
  Standard errors: heteroskedasticity-robust, cluster-robust, bootstrap

THE ORDER MATTERS:
  1. Specify the estimand
  2. Argue identification (causal structure + assumption)
  3. Choose estimator
  4. Report estimate with uncertainty
  Skipping step 2 (going from data → estimate without causal argument)
  produces correlations, not causal effects, regardless of statistical sophistication
```

---

## Common Errors in Empirical Work

The effect of undisclosed analysis flexibility depends on the choices and
the design. In one simulation, combining four specific kinds of flexibility
raised the false-positive rate to 60.7%. [@simmons2011flexibility, table 1]
Low-powered designs can also exaggerate effect magnitudes among results
selected for statistical significance. [@gelman2014power]

```
HARKing (Hypothesizing After Results are Known):
  Run analysis → find what's significant → write paper claiming that was the hypothesis
  Result: published findings with massively inflated false positive rates
  Fix: pre-registration (write hypothesis + analysis plan BEFORE seeing data)
  OSF (Open Science Framework), AEA Trial Registry, ClinicalTrials.gov

P-HACKING / RESEARCHER DEGREES OF FREEDOM:
  Optional stopping: check p-value repeatedly, stop when p<0.05
  Multiple endpoints: test 10 outcomes, report only the significant one
  Flexible covariates: add/remove controls until p<0.05
  Subsetting: analyze all subgroups until one is significant
  → Searching across analyses and reporting one significant result
    can raise the false-positive rate above the nominal threshold
  Fix: pre-registration, multiple comparison correction, sequential testing methods

UNDERPOWERED STUDIES:
  Small samples can yield noisy estimates
  → Selecting only statistically significant results can favor estimates
    with exaggerated magnitude
  Fix: plan sample size using a plausible effect and a practically useful precision

SIMPSON'S PARADOX:
  Trend in each subgroup reverses when groups are combined
  Example: drug appears better overall; but worse in both young and old patients
  Reason: confounding by age (old patients get drug more AND have worse outcomes)
  Fix: stratify by confounders before combining; causal analysis of the DAG

OVERFITTING:
  In-sample fit ↑ with complexity; out-of-sample performance ↓
  p-value on individual coefficient: not a model selection criterion
  Fix: cross-validation, held-out test sets, information criteria (AIC/BIC/LOO-CV)
```

---

## Module Map

```
statistics-applied/
├── 00-OVERVIEW.md           ← you are here
├── 01-EXPERIMENTAL-DESIGN.md  RCT, power, factorial, blocking, adaptive
├── 02-AB-TESTING.md            Online experiments, CUPED, SRM, bandits
├── 03-QUASI-EXPERIMENTAL.md    DiD, RDD, IV, synthetic control, event study
├── 04-BAYESIAN-PRACTICE.md     Stan/PyMC, MCMC, credible intervals, hierarchical
└── 05-RELIABILITY-SPC.md       Weibull, bathtub curve, control charts, Cpk

COMPLEMENTS:
  mathematics/20-STATISTICS — statistical theory (probability, inference, asymptotic)
  data-science/13-CAUSAL-INFERENCE — causal ML (DML, causal forests, CATE estimation)
  This directory — the practice: experimental design, A/B infrastructure, tools
```

---

## Decision Cheat Sheet

| Question | Answer |
|----------|--------|
| What does a 95% CI actually mean? | If we repeated this sampling procedure many times, ~95% of computed CIs would contain the true parameter. NOT "95% probability the true value is here." |
| What does p=0.03 actually mean? | P(data this extreme or more extreme \| H0 is true) = 0.03. Not: probability H0 is true = 3%. Not: 97% chance the effect is real. |
| Frequentist vs Bayesian — when to use which? | Frequentist: pre-specified type I error control, regulatory, repeated-use procedures. Bayesian: decision under uncertainty, hierarchical models, sequential updating, small samples with domain knowledge. |
| What is Pearl's rung 2? | Interventional distribution: P(Y\|do(X)) — what happens when you actively set X. Distinct from P(Y\|X) (observation). Requires randomization or causal identification assumption. |
| What is an estimand? | The specific treatment effect you want to estimate — defined by the target population and the strategy for handling intercurrent events. Precedes choice of estimator. |
| What is HARKing? | Hypothesizing After Results are Known — writing a hypothesis to match the significant finding. Inflates false positive rates dramatically. Fixed by pre-registration. |

---

## CS and Formal Methods Bridges

| Applied statistics concept | Formal / CS analogue |
|---|---|
| Pre-registration (write analysis plan before data) | Compile-time constraint checking: hypotheses and analysis plans specified before the program runs catch errors (HARKing, p-hacking) that runtime checking cannot; analogous to type checking vs. runtime exceptions |
| Estimand → estimator → estimate | Specification → implementation → output: the estimand is the formal specification (what you want to measure); the estimator is the algorithm; the estimate is the computed output. Changing implementation must not change the specified quantity |
| Identification assumption | Precondition / invariant: a logical condition that must hold for causal inference to be valid; untestable from the same data — analogous to a function precondition that cannot be verified from inside the function body |
| DAG (Directed Acyclic Graph, causal structure) | Dataflow / dependency graph: causal DAGs formalize the data-generating process; d-separation is the criterion for conditional independence, analogous to information isolation between pipeline stages |
| Randomization (breaks confounding) | Independent random source breaks coupling: T ⊥⊥ (Y(0), Y(1)) isolates treatment from all confounders — analogous to breaking component coupling by introducing a statistically independent control variable |
| Potential outcomes Y(1), Y(0) | Counterfactual semantics: two "runs" of the same world under different inputs, never simultaneously observable — mirrors counterfactual reasoning in formal program verification and causal model checking |
| Pearl's ladder (association → intervention → counterfactual) | Three levels of query expressiveness: observational (SELECT), interventional (do-calculus = mutilated model), counterfactual (structural equations + noise). Each requires strictly more model information than the previous |
| P-value misinterpretation | A p-value is a tail area under a specified null model. A posterior probability for the null requires a model and prior that assign probability to it. [@asa2016pvalues, principles 1–2] |

## Common Confusion Points

**Statistical significance ≠ practical significance:** A small p-value can accompany a small effect, and a large estimated effect can come with substantial uncertainty. For a practical decision, examine the estimated effect, its uncertainty, and the size of effect that matters in context. [@asa2016pvalues, principle 5]

**Replication depends on the sample and criterion:** In the Open Science Collaboration's 2015 project, 36% of replications were statistically significant and 47% of the original effect estimates fell within the corresponding replication's 95% confidence interval. The project examined 100 studies from three psychology journals. These percentages describe different criteria applied to that sample. [@osc2015reproducibility, abstract]

**Identification assumptions need different checks:** With adjustment for measured covariates, the observed data can reveal lack of treatment overlap. Conditional exchangeability also requires a causal argument about unmeasured confounding. An overlap diagnostic cannot establish that argument. [@hernan2020whatif, ch. 3]

**Pre-registration doesn't prevent learning from data:** Pre-registration specifies the primary analysis. Post-hoc exploratory analyses are still valid — just labeled "exploratory." The distinction is between confirmatory (pre-registered, strict type I error) and exploratory (hypothesis-generating, not inferentially valid alone).

See also [Census Fieldwork](07-CENSUS-FIELDWORK.md).

See also [Censuses and Statistical Confidentiality](08-CENSUS-CONFIDENTIALITY.md).

See also [Disability and Labor-Force Measurement](09-DISABILITY-LABOR-FORCE-MEASUREMENT.md).

See also [How Inflation Indices Are Built](10-HOW-INFLATION-INDICES-ARE-BUILT.md).

See also [Longitudinal Surveys and Panel Attrition](11-LONGITUDINAL-SURVEYS-ATTRITION.md).

See also [Household Formation and Demographic Measurement](12-HOUSEHOLD-FORMATION-MEASUREMENT.md).

See also [Population Registers and Register-Based Censuses](18-REGISTER-BASED-CENSUSES.md).

See also [Small-Area Estimates from Sample Surveys](21-SMALL-AREA-SURVEY-ESTIMATES.md).

See also [School Enrollment Statistics and Cohort Measures](22-SCHOOL-ENROLLMENT-COHORTS.md).

See also [Labor Force Participation Denominators](LABOR-FORCE-PARTICIPATION-DENOMINATORS.md).

See also [Robust measures of spread](ROBUST-MEASURES-OF-SPREAD.md).

See also [Simpson’s paradox in admissions data](SIMPSONS-PARADOX-IN-ADMISSIONS-DATA.md).

## Related articles

- [Residual seasonality in official GDP statistics](RESIDUAL-SEASONALITY-IN-OFFICIAL-GDP-STATISTICS.md)
- [Commuting flows in official statistics](COMMUTING-FLOWS-IN-OFFICIAL-STATISTICS.md)
- [Measuring language use in the Canadian census](MEASURING-LANGUAGE-USE-IN-THE-CANADIAN-CENSUS.md)
