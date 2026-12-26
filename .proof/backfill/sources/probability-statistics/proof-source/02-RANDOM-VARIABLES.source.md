---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 02-RANDOM-VARIABLES.md or promote .proof/backfill/sources/probability-statistics/proof-source/02-RANDOM-VARIABLES.source.md after review"
proof_original: "02-RANDOM-VARIABLES.md"
proof_repair_command: "proof backfill 02-RANDOM-VARIABLES.md --output-source .proof/backfill/sources/probability-statistics/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:probability-statistics:random-variables
kind: guide
module: probability-statistics
section: probability-statistics
title: Random Variables and Distributions
status: source-custody
source_custody: partial
current_path: probability-statistics/02-RANDOM-VARIABLES.md
canonical_path: probability-statistics/02-RANDOM-VARIABLES.md
backsource_ids: [proof-backfill:probability-statistics:02-random-variables, git-history:probability-statistics:02-random-variables]
concepts: [random, variables]
root_concepts: [random, variables]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Random Variables and Distributions

## The Big Picture

```
+------------------------------------------------------------------+
|                   DISTRIBUTION FAMILIES                          |
+------------------------------------------------------------------+
|                                                                  |
|  DISCRETE                      CONTINUOUS                        |
|  +--------------------+        +--------------------+           |
|  | Bernoulli          |        | Uniform            |           |
|  | Binomial           |        | Normal (Gaussian)  |           |
|  | Geometric          |        | Exponential        |           |
|  | Negative Binomial  |        | Gamma              |           |
|  | Poisson            |        | Beta               |           |
|  | Hypergeometric     |        | Cauchy             |           |
|  | Categorical        |        | Student-t          |           |
|  | Multinomial        |        | Chi-squared        |           |
|  +--------------------+        | Log-normal         |           |
|                                | Pareto (heavy tail)|           |
|  DERIVED FROM NORMAL           +--------------------+           |
|  +-----------------------------+                                |
|  | Chi-squared: sum of sq normal r.v.s                         |
|  | t-distribution: normal / sqrt(chi-sq / n)                   |
|  | F-distribution: ratio of chi-squareds                       |
|  | Wishart: multivariate chi-squared (for covariances)         |
|  +-----------------------------+                                 |
   |                                                               |
   |  EXPONENTIAL FAMILY (unified framework)                       |
   |  Normal, Poisson, Exponential, Binomial, Gamma, Beta, ...     |
+------------------------------------------------------------------+
```

---

## Characterizing a Distribution

A cumulative distribution function specifies the law of any real-valued
random variable. A probability mass function describes a discrete law,
while a Lebesgue density describes an absolutely continuous law
[@pennStateProbabilityDistributions, §3.7]. The characteristic function
also specifies the law, including when it is neither discrete nor
absolutely continuous.

```
  1. CDF (Cumulative Distribution Function)
     F(x) = P(X <= x)
     Always exists. Right-continuous, non-decreasing, F(-inf)=0, F(+inf)=1.
     Works for discrete, continuous, and mixed.

  2. PMF (Probability Mass Function) -- discrete only
     p(x) = P(X = x)
     F(x) = Sum_{k <= x} p(k)

  3. PDF (Probability Density Function) -- absolutely continuous
     f(x) such that P(X in A) = Integral_A f(x) dx
     f >= 0, Integral f = 1.  Note: f(x) is NOT P(X = x).

  4. Characteristic function
     phi_X(t) = E[e^{itX}]    (Fourier transform of the distribution)
     Always exists. Uniquely determines the distribution.
     phi_{X+Y}(t) = phi_X(t) phi_Y(t)  if X, Y independent.
```

**The characteristic function** is the probability theorist's tool of choice for proving the CLT and computing distributions of sums. The moment generating function E[e^{tX}] (the Laplace transform of the distribution) works when it exists in a neighborhood of 0, but the CF always exists.

---

## Moments and Cumulants

```
  MOMENTS (raw and central)
  E[X^k]          = k-th raw moment
  E[(X - mu)^k]   = k-th central moment  (mu = E[X])

  mu = E[X]        mean (1st raw moment)
  Var(X) = E[(X-mu)^2] = E[X^2] - mu^2  (2nd central moment)
  sigma = sqrt(Var(X))   standard deviation

  Skewness = E[(X-mu)^3] / sigma^3    (3rd standardized moment)
  Kurtosis = E[(X-mu)^4] / sigma^4    (4th standardized moment)
             Excess kurtosis = kurtosis - 3
             Normal has excess kurtosis 0.

  CUMULANTS (cleaner for sums)
  log E[e^{tX}] = Sum_k kappa_k t^k / k!
  kappa_1 = mean, kappa_2 = variance, kappa_3 = skewness x sigma^3
  For independent X,Y: kappa_k(X+Y) = kappa_k(X) + kappa_k(Y)  (all k)
  For Normal: all cumulants beyond kappa_2 are zero.
```

---

## The Normal Distribution — Central Object

```
  X ~ Normal(mu, sigma^2)

  PDF:   f(x) = (1 / sqrt(2 pi sigma^2)) exp(-(x-mu)^2 / (2 sigma^2))
  CDF:   Phi((x-mu)/sigma)  where Phi = standard normal CDF
  MGF:   exp(mu*t + sigma^2*t^2/2)
  CF:    exp(i*mu*t - sigma^2*t^2/2)
  E[X] = mu,  Var(X) = sigma^2

  KEY PROPERTIES:
  1. Stable: Normal + Normal = Normal (same family under convolution)
  2. Maximum entropy given fixed mean and variance
  3. Closed under linear transformations: aX + b ~ Normal(a*mu+b, a^2*sigma^2)
  4. Sum of n i.i.d. Normal: X_bar ~ Normal(mu, sigma^2/n)
```

**Multivariate Normal**:

```
  X ~ N(mu, Sigma)   where mu in R^n, Sigma is n x n PSD matrix

  PDF: (2 pi)^{-n/2} |Sigma|^{-1/2} exp(-1/2 (x-mu)^T Sigma^{-1} (x-mu))

  Key: Marginals and conditionals of multivariate Normal are Normal.
  Conditional: (X_1 | X_2 = x_2) ~ Normal(mu_1 + Sigma_12 Sigma_22^{-1}(x_2 - mu_2),
                                            Sigma_11 - Sigma_12 Sigma_22^{-1} Sigma_21)
```

---

## Common Distribution Reference

### Discrete Distributions

| Distribution | Parameters | Mean | Variance | Key Use |
|---|---|---|---|---|
| Bernoulli(p) | p in [0,1] | p | p(1-p) | Binary outcome |
| Binomial(n,p) | n>=1, p in [0,1] | np | np(1-p) | k successes in n trials |
| Geometric(p) | p in (0,1] | 1/p | (1-p)/p^2 | Trials until first success |
| NegBin(r,p) | r>=1, p in (0,1] | r/p | r(1-p)/p^2 | Trials until r-th success |
| Poisson(lambda) | lambda > 0 | lambda | lambda | Counts in fixed interval |
| Hypergeometric | N,K,n | nK/N | --- | Sampling without replacement |

**Poisson as Binomial limit**: Bin(n, lambda/n) -> Poisson(lambda) as n -> inf. The Poisson distribution models rare events in a large number of trials.

### Continuous Distributions

| Distribution | Parameters | Mean | Variance | Key Use |
|---|---|---|---|---|
| Uniform(a,b) | a < b | (a+b)/2 | (b-a)^2/12 | No information prior |
| Exponential(lambda) | lambda > 0 | 1/lambda | 1/lambda^2 | Waiting times |
| Gamma(alpha, beta) | alpha,beta > 0 | alpha/beta | alpha/beta^2 | Sum of exponentials |
| Beta(alpha, beta) | alpha,beta > 0 | alpha/(alpha+beta) | --- | Probabilities, Bayesian priors |
| Normal(mu, sigma^2) | sigma > 0 | mu | sigma^2 | Universal via CLT |
| Log-Normal(mu, sigma^2) | --- | e^{mu + sigma^2/2} | --- | Multiplicative processes |
| Cauchy(x_0, gamma) | --- | undefined | undefined | Heavy tails, no moments |
| Pareto(x_m, alpha) | x_m,alpha > 0 | depends | depends | Power law tails |
| Student-t(nu) | nu > 0 | 0 (nu>1) | nu/(nu-2) | Inference with unknown variance |
| Chi-squared(k) | k > 0 | k | 2k | Sum of squared normals |

---

## The Exponential Family

Many distributions share a common structure — the exponential family:

```
  p(x | theta) = h(x) exp(eta(theta)^T T(x) - A(theta))

  Where:
  h(x)      = base measure (often 1)
  eta(theta) = natural parameters
  T(x)      = sufficient statistics
  A(theta)  = log-partition function (cumulant generating function of T)

  Examples:
  Normal(mu, sigma^2):   eta = (mu/sigma^2, -1/(2 sigma^2))
                         T(x) = (x, x^2)
  Poisson(lambda):       eta = log(lambda), T(x) = x
  Binomial(n, p):        eta = log(p/(1-p)), T(x) = x  (logit!)
  Exponential(lambda):   eta = -lambda, T(x) = x
```

**Why the exponential family matters**:
1. **Sufficient statistics**: T(X) contains all information about theta (Fisher-Neyman factorization)
2. **Conjugate priors**: The Bayesian prior for an exponential family likelihood is itself in the exponential family
3. **Information geometry**: The natural parameters eta form coordinates on the statistical manifold
4. **MLE**: The MLE equation reduces to E_theta[T(X)] = T_bar (sample average of sufficient statistics)
5. **GLMs**: Generalized linear models use exponential family distributions as response distributions

**Computational complexity of inference — the TCS angle.** Exponential families are computationally tractable because: (1) the sufficient statistic T(x) has fixed dimension k regardless of sample size n, so Bayesian updates are O(k) per observation; (2) the MLE reduces to solving E[T(X)] = T̄ (moment matching), a k-dimensional convex problem; (3) conjugate priors give closed-form posteriors. Breaking the exponential family assumption makes inference fundamentally harder: computing the partition function Z(θ) = ∫ h(x)exp(η^T T(x)) dx is #P-hard for general graphical models (e.g., Ising model on general graphs). This is why MCMC and variational inference exist — they approximate the intractable partition function. The exponential family / non-exponential boundary is essentially the tractable / intractable boundary for exact Bayesian inference.

---

## Multivariate Distributions and Copulas

**Joint distributions** when X and Y are not independent:

```
  Joint PDF: f(x,y)   with f(x,y) >= 0 and Double integral f = 1
  Marginals: f_X(x) = Integral f(x,y) dy
  Conditional: f_{Y|X}(y|x) = f(x,y) / f_X(x)

  Covariance: Cov(X,Y) = E[(X-muX)(Y-muY)] = E[XY] - E[X]E[Y]
  Correlation: rho = Cov(X,Y) / (sigma_X * sigma_Y)  in [-1,1]

  WARNING: rho = 0 does NOT imply independence.
  Uncorrelated means no LINEAR dependence, not no dependence.
```

**Copulas** (Sklar's theorem): Any joint CDF F(x,y) can be written as:

```
  F(x,y) = C(F_X(x), F_Y(y))

  Where C: [0,1]^2 -> [0,1] is the copula.
  The copula captures dependence structure SEPARATELY from marginals.

  Common copulas:
  Gaussian copula: dependence from multivariate normal (but with arbitrary marginals)
  Clayton: stronger lower-tail dependence
  Gumbel: stronger upper-tail dependence
  t-copula: heavy-tail joint dependence
```

Copulas matter in risk management and finance — the 2008 financial crisis partly arose from mis-specifying copula structure (using Gaussian when actual tail dependence was much stronger).

---

## Transforms and Their Uses

```
  MOMENT GENERATING FUNCTION (MGF)
  M_X(t) = E[e^{tX}]
  When it exists near t=0: E[X^k] = M_X^{(k)}(0)   (k-th derivative at 0)
  M_{X+Y}(t) = M_X(t) M_Y(t)  if X, Y independent.
  Does NOT always exist (e.g., Cauchy distribution).

  CHARACTERISTIC FUNCTION
  phi_X(t) = E[e^{itX}]  (always exists)
  Inversion: f(x) = (1/2 pi) Integral phi_X(t) e^{-itx} dt
  If phi_X = phi_Y then X and Y have the same distribution.

  PROBABILITY GENERATING FUNCTION (discrete only)
  G_X(z) = E[z^X] = Sum_k P(X=k) z^k
  Useful for sums of random counts.
  G_{X+Y}(z) = G_X(z) G_Y(z)  if X, Y independent.

  LAPLACE TRANSFORM
  L_X(s) = E[e^{-sX}]  (for X >= 0)
  Connects to waiting-time analysis, reliability, queueing.
```

---

## High-Dimensional and Multivariate Distributions

```
  WISHART DISTRIBUTION: W ~ Wishart(Sigma, n)
  The multivariate generalization of chi-squared.
  If X_i ~ Normal(0, Sigma) iid, then S = Sum X_i X_i^T ~ Wishart(Sigma, n).
  Conjugate prior for the precision matrix (inverse covariance) in Bayesian inference.

  MULTIVARIATE t-DISTRIBUTION: t_nu(mu, Sigma)
  Heavier tails than multivariate Normal; approaches MVN as nu → ∞.
  Arises in Bayesian posterior predictive distributions.
  Marginals are univariate t.

  DIRICHLET DISTRIBUTION: Dir(alpha_1, ..., alpha_K)
  Conjugate prior for categorical/multinomial probabilities.
  Support: simplex {p: p_i >= 0, Sum p_i = 1}.
  alpha = (1,...,1): Uniform on simplex.
  alpha = (0.1,...,0.1): Concentrated near vertices (sparse).
  Foundation of topic models (LDA) and Bayesian nonparametrics (Dirichlet process).

  SUB-GAUSSIAN DISTRIBUTIONS (distributional class, not a single distribution):
  X is sub-Gaussian(sigma) if: E[exp(t(X-mu))] <= exp(sigma^2 t^2 / 2) for all t.
  Includes: Gaussian, bounded r.v.s, Rademacher (±1).
  Does NOT include: exponential, chi-squared, Cauchy.
  Modern lens for concentration: sub-Gaussian tails give Hoeffding-type bounds;
  sub-exponential tails give Bernstein-type bounds.
  See 01-PROBABILITY-FOUNDATIONS for the full concentration hierarchy.
```

---

## Order Statistics and Extreme Values

For X_1, ..., X_n i.i.d. with CDF F(x):

```
  Order statistics: X_{(1)} <= X_{(2)} <= ... <= X_{(n)}
  (sorted sample)

  CDF of X_{(k)}: F_{(k)}(x) = Sum_{j=k}^{n} C(n,j) F(x)^j (1-F(x))^{n-j}

  Minimum X_{(1)}: P(X_{(1)} > x) = (1-F(x))^n -> e^{-n(1-F(x))}
  Maximum X_{(n)}: P(X_{(n)} <= x) = F(x)^n
```

**Extreme Value Theory**: The maximum of many i.i.d. r.v.s converges (after normalization) to one of three limiting distributions — Frechet, Weibull, or Gumbel (the max-stable distributions). This is the "other CLT" for extremes rather than averages.

---

## Cross-References

- `probability-statistics/01-PROBABILITY-FOUNDATIONS.md` — sample spaces and measures that random variables push forward into distributions.
- `probability-statistics/03-LIMIT-THEOREMS.md` — asymptotic behavior of sums and averages of random variables.
- `probability-statistics/05-STATISTICAL-INFERENCE.md` — distribution families become likelihood models for inference.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Whether a single binary outcome is enough | Bernoulli model | The parameter is a probability, not a rate |
| Whether fixed independent binary trials are counted | Binomial model | Fixed `n` and independent trials are structural assumptions |
| Whether counts arise from rare independent events | Poisson model | Equidispersion fails under clustering or heterogeneity |
| Whether count variance exceeds the mean | Negative binomial model | Overdispersion may indicate latent mixture, not a different mechanism |
| Whether waiting times are memoryless | Exponential model | Memorylessness is strong and often physically false |
| Whether positive waiting/sum data accumulate | Gamma model | Parameterization conventions differ across texts and software |
| Whether additive noise or sums dominate | Normal model | Tails and bounds matter even when CLT intuition applies |
| Whether multiplicative growth creates skew | Log-normal model | Moments can be dominated by tail behavior |
| Whether a probability/proportion needs a prior | Beta model | Shape parameters encode pseudo-count assumptions |
| Whether variance is estimated with small samples | Student-t model | Degrees of freedom control tail thickness |
| Whether extremely heavy tails break moments | Cauchy model | Mean and variance do not exist |
| Whether tail power laws dominate | Pareto model | Tail-index estimation is sample-threshold sensitive |

---

## Common Confusion Points

**"Density f(x) is a probability."**
No. For continuous distributions, P(X = x) = 0 for every x. The density f(x) is the Radon-Nikodym derivative of P_X w.r.t. Lebesgue measure. Probabilities come from integrating f over intervals. f(x) can be greater than 1 (e.g., Beta(5,1) near x=1 has f(1)=5).

**"Uncorrelated implies independent."**
Only for multivariate Normal. The classic counterexample: X ~ Uniform(-1,1), Y = X^2. Then Cov(X,Y) = E[X^3] - E[X]E[X^2] = 0, yet Y is completely determined by X.

**"The MGF always exists."**
The Cauchy distribution has no MGF (its tails are too heavy — E[e^{tX}] = inf for any t > 0). The characteristic function E[e^{itX}] always exists because |e^{itX}| = 1.

**"The Poisson distribution is an approximation."**
It is the exact distribution for counts in a Poisson process — events occurring at constant rate lambda with independent inter-arrival times. It is also the Binomial limit, but Poisson processes are physically real (radioactive decay, shot noise).

**"Higher moments always exist."**
For distributions with heavy tails (Pareto with alpha <= 2, Student-t with nu <= 2, Cauchy), variance is infinite. For Cauchy, even the mean is undefined (the integral doesn't converge absolutely).

See also [Expected hitting times](EXPECTED-HITTING-TIMES.md).

See also [The law of total variance](LAW-OF-TOTAL-VARIANCE.md).
