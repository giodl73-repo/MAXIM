---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 13-CAUSAL-INFERENCE.md or promote .proof/backfill/sources/data-science/proof-source/13-CAUSAL-INFERENCE.source.md after review"
proof_original: "13-CAUSAL-INFERENCE.md"
proof_repair_command: "proof backfill 13-CAUSAL-INFERENCE.md --output-source .proof/backfill/sources/data-science/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:data-science:causal-inference
kind: guide
module: data-science
section: data-science
title: Causal Inference
status: source-custody
source_custody: partial
current_path: data-science/13-CAUSAL-INFERENCE.md
canonical_path: data-science/13-CAUSAL-INFERENCE.md
backsource_ids: [proof-backfill:data-science:13-causal-inference, git-history:data-science:13-causal-inference]
concepts: [causal, inference]
root_concepts: [causal, inference]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Causal Inference
## Beyond Correlation — DAGs, Do-Calculus, and Causal ML

```
THE CAUSAL INFERENCE HIERARCHY (Pearl's Ladder of Causation)

  Level 3: Counterfactual     "What if I had done X instead of Y?"
           Imagining worlds   PNS, attribution, blame, necessity/sufficiency
                              ↑ Requires structural causal model

  Level 2: Intervention       "What happens if I do X?"
           Doing              do-calculus, randomized trials, treatment effect
                              ↑ Observational data + identifiability conditions

  Level 1: Association        "What happens when I observe X?"
           Seeing             Correlation, regression, conditional probability
                              ← All classical statistics lives here
```

---

## 1. The Fundamental Problem of Causal Inference

For unit i, define potential outcomes:
```
  Yᵢ(1) = outcome if unit i receives treatment
  Yᵢ(0) = outcome if unit i receives control

  Observed: Yᵢ = Dᵢ Yᵢ(1) + (1-Dᵢ) Yᵢ(0)  where Dᵢ ∈ {0,1}

  Individual treatment effect: τᵢ = Yᵢ(1) - Yᵢ(0)

  FUNDAMENTAL PROBLEM: we can never observe both Yᵢ(1) and Yᵢ(0)
  for the same unit at the same time.
```

**ATE (Average Treatment Effect)**: `τ = E[Y(1) - Y(0)] = E[Y(1)] - E[Y(0)]`

**ATT (Average Treatment Effect on the Treated)**: `E[Y(1) - Y(0) | D=1]`

**Why correlation ≠ causation**:
```
  E[Y|D=1] - E[Y|D=0] = ATE + Selection bias

  Selection bias: treated and control differ on confounders
  E.g., healthier people choose to exercise → exercise seems more beneficial than it is
```

---

## 2. Directed Acyclic Graphs (DAGs)

A DAG G = (V, E) encodes causal structure:
- Nodes V = variables (observed + latent)
- Directed edges X → Y mean "X is a direct cause of Y"
- Acyclicity: no directed path from X back to X

**Structural Causal Model (SCM)**:
```
  Each variable Xᵢ has an assignment equation:
    Xᵢ = fᵢ(Pa(Xᵢ), Uᵢ)

  Pa(Xᵢ) = parents (direct causes)
  Uᵢ = exogenous noise (independent across variables)

  Joint distribution: p(x) = Π_i p(xᵢ | pa(xᵢ))  ← Markov factorization
```

**Three fundamental graph patterns (d-separation building blocks)**:
```
  Chain:     X → Z → Y     (mediation)
  Fork:      X ← Z → Y     (common cause / confounder)
  Collider:  X → Z ← Y     (common effect)

  d-separation: X ⊥ Y | C if all paths between X and Y are blocked by C

  Chain:    blocked by conditioning on Z  (mediation blocked)
  Fork:     blocked by conditioning on Z  (confounder removed)
  Collider: OPENED by conditioning on Z   (Berkson's paradox — selection bias)
```

**D-separation algorithm**: for sets X, Y, Z:
1. Find all paths (ignoring edge direction) between X and Y
2. A path is blocked by Z if it contains a non-collider in Z, OR a collider not in Z (and no descendant in Z)
3. X ⊥⊥ Y | Z iff all paths blocked

---

## 3. Interventions and the Do-Operator

In a structural causal model, an ideal intervention replaces the equation that normally determines the intervened variable. Conditioning simply selects observations with the given value from the original distribution [@pearl2019causal].

**Observational**: P(Y | X=x) — what Y looks like in the world among those with X=x. Includes selection effects.

**Interventional**: P(Y | do(X=x)) — what Y looks like if we force X=x for everyone. Cuts all incoming edges to X.

```
  Graphically: do(X=x) removes all arrows into X in the DAG

  Original graph:  Z → X → Y     P(Y|X=x) ≠ P(Y|do(X=x)) if Z also affects Y
  After do(X=x):   Z   X → Y     Z no longer confounds X→Y
```

**Do-calculus** (Pearl 1995): three rules for transforming interventional quantities into observational ones:

```
  Rule 1: Insertion/deletion of observations
    P(y | do(x), z, w) = P(y | do(x), w)   if Y ⊥⊥ Z | X,W in G_{X̄}

  Rule 2: Action/observation exchange
    P(y | do(x), do(z), w) = P(y | do(x), z, w)   if Y ⊥⊥ Z | X,W in G_{X̄, Z_}

  Rule 3: Insertion/deletion of actions
    P(y | do(x), do(z), w) = P(y | do(x), w)   if Y ⊥⊥ Z | X,W in G_{X̄, Z̄(W)}

  Complete: any identifiable causal query is derivable from these 3 rules.
```

---

## 4. Identification Strategies

### Backdoor Criterion
A set Z satisfies the backdoor criterion for (X,Y) if:
1. Z blocks all backdoor paths from X to Y (paths into X)
2. Z contains no descendant of X on the path to Y

```
  If Z satisfies backdoor criterion:
  P(Y | do(X=x)) = Σ_z P(Y | X=x, Z=z) P(Z=z)

  ← Adjustment formula: control for Z to identify causal effect

  Example:
    Confounder Z → X and Z → Y:
    Backdoor: control for Z
    ATE = E_Z[E[Y | X=1, Z]] - E_Z[E[Y | X=0, Z]]
```

### Frontdoor Criterion
When X → Y is confounded by unmeasured U, but there's a measured mediator M:
```
  U → X → M → Y,  U → Y (but U unmeasured)

  Frontdoor adjustment:
  P(Y|do(X=x)) = Σ_m P(M=m|X=x) Σ_{x'} P(Y|X=x', M=m) P(X=x')

  Works because:
    X → M is unconfounded (U doesn't affect M directly)
    M → Y conditional on X is unconfounded
```

---

## 5. Randomized Controlled Trials (RCTs)

**Gold standard**: assign treatment randomly, so:
```
  D ⊥⊥ (Y(0), Y(1))   ← treatment independent of potential outcomes

  → E[Y|D=1] - E[Y|D=0] = E[Y(1) - Y(0)] = ATE
  No confounding possible.
```

**Randomization eliminates selection bias** by making treated/control groups comparable on all measured and unmeasured confounders in expectation.

**ITT vs LATE**:
- Intent-to-Treat (ITT): ATE of assignment (ignore compliance)
- Local Average Treatment Effect (LATE): ATE for compliers only (use IV)

**External validity / generalization**: RCT gives ATE for the trial population. Generalizing to other populations requires assumptions (transportability).

---

## 6. Observational Methods — Provenance and Context

Each observational method originates from a different discipline and carries
discipline-specific vocabulary:

```
Method          Origin discipline    Key papers / provenance
──────────────  ───────────────────  ─────────────────────────────────────────────
PSM / IPW       Epidemiology /        Rosenbaum & Rubin (1983): propensity scores
                clinical statistics   Robins (1994): marginal structural models
                                      Standard in: drug/device trials, observational
                                      health studies, comparative effectiveness

Doubly robust   Semiparametric        Scharfstein et al. (1999); Robins & Rotnitzky
                statistics            Consistent if *either* model is correct
                                      → standard in modern epidemiology

DiD             Labor economics /     Card & Krueger (1994): minimum wage study
                policy evaluation     Classic "natural experiment" design
                                      Standard in: policy analysis, program eval

Synthetic       Comparative case      Abadie et al. (2003): California tobacco policy
control         studies               For single treated unit (country, state, firm)
                                      Common in: macroeconomics, political economy

IV (2SLS)       Economics /           Card (1995): returns to schooling, distance to college
                econometrics          Wright (1928): original supply/demand identification
                                      Standard in: labor, health, development economics

RD              Political economy /   Lee (2008): electoral RD
                economics             Thistlethwaite & Campbell (1960): original concept
                                      Standard in: education policy, political science

DML             Semiparametric        Chernozhukov et al. (2018): econometrics + ML
                econometrics + ML     Cross-fitting for valid inference post-ML
                                      Now standard in academic economics papers

Causal forests  ML × econometrics     Wager & Athey (2018): Stanford
                                      Honest forests for heterogeneous effects
```

### Propensity Score Matching (PSM)
```
  Propensity score: e(x) = P(D=1 | X=x)
  Rosenbaum-Rubin: D ⊥⊥ (Y(0),Y(1)) | X  ↔  D ⊥⊥ (Y(0),Y(1)) | e(X)

  Dimensionality reduction: balance on scalar e(X) instead of all X

  Methods:
    1. Match treated units to control units with similar e(X)
    2. Inverse propensity weighting (IPW): weight by 1/e(X) or 1/(1-e(X))
    3. Doubly robust estimation: combine outcome model + propensity model
```

**IPW estimator**:
```
  τ̂_{IPW} = (1/n) Σ [ Dᵢ Yᵢ / ê(Xᵢ)  -  (1-Dᵢ) Yᵢ / (1-ê(Xᵢ)) ]
```

**Doubly robust** (AIPW): consistent if either outcome model or propensity model is correctly specified.

### Difference-in-Differences (DiD)
```
  Parallel trends assumption: E[Y(0)_{t=1} - Y(0)_{t=0} | D=1]
                             = E[Y(0)_{t=1} - Y(0)_{t=0} | D=0]

  Treated group and control group would have had the same time trend absent treatment.

  DiD estimator:
  τ̂ = (Ȳ_{treated,post} - Ȳ_{treated,pre}) - (Ȳ_{control,post} - Ȳ_{control,pre})

  Regression form:
  Yᵢₜ = α + βDᵢ + γPostₜ + τ(Dᵢ × Postₜ) + εᵢₜ
  τ is the DiD coefficient.
```

**Synthetic control**: when only one unit treated, construct a weighted combination of control units that matches the pre-treatment trajectory.

### Instrumental Variables (IV)
```
  Setting: X → Y but X ← U → Y  (unmeasured confounder U)

  Instrument Z: affects X but not Y directly, unrelated to U

  Validity assumptions:
    Relevance: Cov(Z, X) ≠ 0  (Z predicts treatment)
    Exclusion restriction: Z → Y only through X (Z has no direct effect on Y)
    Independence: Z ⊥⊥ U  (Z is exogenous)

  2SLS (Two Stage Least Squares):
    Stage 1: X̂ = α + βZ + ... (project X onto Z)
    Stage 2: Y = γ X̂ + δ + ...

  IV estimate: τ_IV = Cov(Y,Z) / Cov(X,Z)  ← ratio of reduced forms
```

**LATE interpretation**: IV identifies treatment effect for compliers (those whose treatment status is changed by Z), not all units.

### Regression Discontinuity (RD)
```
  Assignment: D = 1{score ≥ cutoff c}
  Near the cutoff: treated ≈ control (local RCT)

  Sharp RD estimator:
  τ̂ = lim_{x↓c} E[Y|X=x] - lim_{x↑c} E[Y|X=x]

  Local polynomial regression near the cutoff.
  Bandwidth selection is critical.
```

---

## 7. Causal ML

### Double Machine Learning (DML) — Chernozhukov et al. 2018
```
  Semi-parametric setup: Y = τD + g(X) + ε,  D = m(X) + v

  Naive ML: fit Y~D+X directly → regularization biases τ̂

  DML (Orthogonalization):
    1. Fit Ỹ = Y - Ê[Y|X] (residualize outcome on controls)
    2. Fit D̃ = D - Ê[D|X] (residualize treatment on controls)
    3. τ̂ = Cov(Ỹ, D̃) / Var(D̃)

    → √n-consistent and asymptotically normal under mild ML assumptions
    → Any ML method can be used in steps 1-2 (neural net, forest, etc.)
    → Cross-fitting required (train on one half, predict on other) to avoid overfitting bias
```

### Causal Forests (Wager & Athey 2018)
```
  Goal: estimate heterogeneous treatment effects τ(x) = E[Y(1)-Y(0)|X=x]

  Causal forest: random forest variant where splits maximize variance of τ̂(x)

  Local CATE: for test point x₀, weight training obs by proximity:
  τ̂(x₀) = Σᵢ αᵢ(x₀) Ỹᵢ / Σᵢ αᵢ(x₀) D̃ᵢ

  Properties:
    Asymptotically normal → confidence intervals
    Honest (uses sample splitting for inference)
    Variable importance: which X explain heterogeneity
```

### Counterfactual Evaluation (Off-Policy Evaluation)
```
  RL/bandit setting: evaluate policy π without deploying it
  Using historical data collected under π₀

  IPS (Inverse Propensity Scoring):
  V̂(π) = (1/n) Σᵢ (π(aᵢ|xᵢ) / π₀(aᵢ|xᵢ)) rᵢ

  Doubly robust OPE: combine direct method + IPS
```

---

## 8. Sensitivity Analysis — When Assumptions Partially Fail

Causal identification relies on untestable assumptions (no unmeasured confounders,
parallel trends, exclusion restriction). Sensitivity analysis quantifies how wrong
the estimate could be if those assumptions fail.

### Rosenbaum Sensitivity Analysis (PSM / Observational Studies)

```
Setup: in a matched study, how strong must unmeasured confounding be to invalidate
the conclusion?

Γ (gamma) = odds ratio of exposure between matched units due to unmeasured confounder U

  Γ = 1:  no unmeasured confounding (standard analysis)
  Γ = 2:  units matched on X can still differ by factor 2 in odds of treatment due to U
  Γ = k:  maximum plausible unmeasured effect is factor k

Procedure:
  For each Γ, compute worst-case p-value (assume U acts maximally to produce false positive)
  Report: "The conclusion holds for Γ up to k; requires Γ > k to overturn."

Example: smoking → lung cancer study
  Rosenbaum (1993): conclusion holds for Γ up to 6
  → An unmeasured confounder must increase odds of smoking 6× to explain away the effect
  → Such a confounder is implausible → conclusion is robust
```

### Manski Partial Identification Bounds

```
Without strong identifying assumptions, report bounds on the causal effect:

Sharp worst-case bounds (Manski 1990):
  If Y ∈ [0, 1] and no assumption on assignment:
    ATE ∈ [E[Y|D=1]·P(D=1) - P(D=0), E[Y|D=1]·P(D=1)]   (trivially wide)

  With monotone treatment selection (selection into treatment is positive):
    ATE ∈ [point estimate - bias bound, point estimate + bias bound]

Partial identification approach:
  State the minimum assumptions needed
  Report the identified set (range of causal effects consistent with data + assumptions)
  Let the width of the interval communicate the cost of weak assumptions
```

### DiD Parallel Trends Falsification (Pre-Trend Tests)

```
Core idea: if parallel trends holds, the treated/control groups should have had
the same time trend *before* treatment. Test this directly with pre-treatment data.

Event study specification:
  Yᵢₜ = αᵢ + λₜ + Σ_{k≠-1} βₖ · 1{t - Tᵢ = k} · Dᵢ + εᵢₜ

  k < 0: pre-treatment periods — βₖ should be ≈ 0 (pre-trends test)
  k ≥ 0: post-treatment periods — βₖ are the dynamic treatment effects

  Plot βₖ with confidence intervals:
    Flat pre-trends (βₖ ≈ 0 for k < 0) → parallel trends plausible
    Diverging pre-trends (βₖ ≠ 0 for k < 0) → parallel trends violated → DiD invalid

Limitations:
  Passing the pre-trends test does not prove parallel trends holds post-treatment.
  It is a necessary, not sufficient, condition.
  (The treatment itself may have changed the trend — then DiD captures the combined effect.)
```

### IV Exclusion Restriction — Local Sensitivity

```
The exclusion restriction Z → Y (only via X) is untestable. Sensitivity approach:
  Parameterize the direct effect: Y = τX + δZ + g(X) + ε
  δ = 0 is the maintained assumption

  Contamination bias: τ̂_{IV} - τ = δ / (Cov(Z,X)/Var(Z)) = δ / β̂_{first_stage}

  Report: "If Z had a direct effect of δ on Y, the LATE estimate would shift by Δ."
  Conley et al. (2012): union of confidence intervals over plausible δ range
```

---

## 9. Identifiability — What Can Be Identified?

Not all causal queries are identifiable from observational data, even with a known graph.

```
  Identifiable: P(Y|do(X)) can be computed from P(V) = observational distribution

  Non-identifiable: hidden confounders that can't be blocked

  Example (non-identifiable):
    U → X, U → Y, X → Y  (U unmeasured)
    Cannot identify X→Y effect from observational data alone.
    Need an instrument or RCT.

  Completeness of do-calculus: an effect is identifiable iff derivable via do-calculus.
  ID algorithm (Shpitser & Pearl): systematic procedure for identifiability.
```

---

## 10. Decision Cheat Sheet

| Method | When applicable | Identifies |
|--------|----------------|-----------|
| RCT | Can randomize | ATE (population) |
| Backdoor adjustment | Observed confounders sufficient | ATE via adjustment |
| Frontdoor | Measured mediator, unmeasured confounder | ATE via mediation |
| IV (2SLS) | Valid instrument exists | LATE (compliers) |
| DiD | Parallel trends plausible, panel data | ATT (post-pre) |
| RD | Assignment by threshold | LATE near cutoff |
| PSM / IPW | Conditional independence plausible | ATE / ATT |
| DML | Semi-parametric, ML nuisance | ATE (efficient) |
| Causal forest | Heterogeneous effects wanted | CATE(x) |

---

## 11. Common Confusion Points

1. **"Controlling for more variables is always better"** — Controlling for a collider (or its descendant) opens a spurious path and introduces bias. You can make things worse by controlling for the wrong variables.

2. **"No unmeasured confounders = ignorability"** — The ignorability assumption D ⊥ (Y(0),Y(1)) | X requires no unmeasured variables that affect both treatment and outcome. This is untestable from observational data.

3. **"A significant IV F-statistic means the instrument is valid"** — F > 10 indicates relevance (Z predicts D). It says nothing about the exclusion restriction (Z doesn't affect Y directly). Validity is untestable and requires subject-matter knowledge.

4. **"DiD requires the groups to have the same pre-treatment levels"** — Parallel trends requires the same *trend*, not level. Groups can have different baseline outcomes as long as they would have evolved in parallel absent treatment.

5. **"Causal inference only works for binary treatments"** — These methods extend to continuous (dose-response), multi-valued, and dynamic treatments. The math is messier but the principles hold.

6. **"Machine learning can solve causal inference with enough data"** — No. More data doesn't resolve confounding. You can estimate correlations precisely with infinite data, but without causal assumptions (RCT or structure), you can't identify causal effects.

7. **"Mediation analysis gives you direct and indirect effects"** — Only under sequential ignorability assumptions. If the mediator is also confounded, natural direct/indirect effects are not identified from data alone.
