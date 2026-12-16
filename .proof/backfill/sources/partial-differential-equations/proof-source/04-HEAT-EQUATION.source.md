---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-HEAT-EQUATION.md or promote .proof/backfill/sources/partial-differential-equations/proof-source/04-HEAT-EQUATION.source.md after review"
proof_original: "04-HEAT-EQUATION.md"
proof_repair_command: "proof backfill 04-HEAT-EQUATION.md --output-source .proof/backfill/sources/partial-differential-equations/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:partial-differential-equations:heat-equation
kind: guide
module: partial-differential-equations
section: partial-differential-equations
title: Heat Equation and Parabolic Systems
status: source-custody
source_custody: partial
current_path: partial-differential-equations/04-HEAT-EQUATION.md
canonical_path: partial-differential-equations/04-HEAT-EQUATION.md
backsource_ids: [proof-backfill:partial-differential-equations:04-heat-equation, git-history:partial-differential-equations:04-heat-equation]
concepts: [heat, equation]
root_concepts: [heat, equation]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Heat Equation and Parabolic Systems

## The Big Picture

The heat equation u_t = α∇²u is the archetype of **irreversible, diffusive evolution**.
It models heat conduction, mass diffusion, Brownian motion, option pricing, and is the
imaginary-time version of the Schrödinger equation.

```
+-----------------------------------------------------------------------+
|              HEAT EQUATION LANDSCAPE                                  |
|                                                                       |
|  FORMS:                                                               |
|  u_t = α∇²u          (heat / diffusion, α = diffusivity)              |
|  u_t = α∇²u + f      (with source f)                                  |
|  u_t = ∇·(D(x)∇u)   (variable diffusivity D)                          |
|  u_t = ∇·(D(u)∇u)   (nonlinear diffusion)                             |
|  iℏψ_t = −(ℏ²/2m)∇²ψ + Vψ   (Schrödinger = i × heat)                  |
|  V_t + ½σ²S²V_SS + rSV_S − rV = 0  (Black-Scholes)                    |
|                                                                       |
|  PROPERTIES:                                                          |
|  • Infinite propagation speed (instantaneous awareness)               |
|  • Immediate regularization (rough → smooth in any ε > 0 time)        |
|  • Irreversible (entropy increases; backward problem ill-posed)       |
|  • Gaussian kernel (the fundamental solution)                         |
|  • Maximum principle (no interior extrema)                            |
|  • Energy dissipation (‖u‖_L² decreases)                              |
|                                                                       |
+-----------------------------------------------------------------------+
```

---

## The Fundamental Solution (Heat Kernel)

On Euclidean space, the heat kernel for constant positive diffusivity is a Gaussian with total mass one [@pde-nolen-heat].

The heat kernel K(x,t) is the solution starting from a point mass at the origin:

```
  PROBLEM:   u_t = α·u_xx  on R,  u(x,0) = δ(x)  (Dirac delta)

  SOLUTION:  K(x,t) = 1/√(4παt) · exp(−x²/4αt)

  In n dimensions:  K(x,t) = (4παt)^{−n/2} · exp(−|x|²/4αt)

  PROPERTIES OF K:
  ┌──────────────────────────────────────────────────────────┐
  │ ∫ K(x,t) dx = 1  for all t > 0  (mass conservation)      │
  │ K(x,t) > 0  for all x, t>0  (strict positivity)          │
  │ K(x,t) → δ(x) as t → 0+                                  │
  │ K(x,t) is a Gaussian: mean 0, variance 2αt               │
  │ K(x,t) → 0 as t → ∞ (spreads to zero)                    │
  └──────────────────────────────────────────────────────────┘

  SOLUTION TO IVP:
  u(x,t) = ∫ K(x−y,t) u₀(y) dy = (K(·,t) * u₀)(x)
  This is CONVOLUTION with the heat kernel.

  SCALING SYMMETRY: K(λx, λ²t) = λ^{−1} K(x,t)
  The heat equation is invariant under x → λx, t → λ²t.
  This diffusive scaling x ~ √t is everywhere in probability theory.
```

---

## Physical Derivation: Fourier's Law + Continuity

```
  FOURIER'S LAW:  heat flux q = −k∇T
  (heat flows from hot to cold; flux proportional to gradient)

  ENERGY CONSERVATION:
  ρc·∂T/∂t = −∇·q + Q  (density × heat capacity × rate = divergence of flux + source)

  SUBSTITUTING:
  ρc·∂T/∂t = ∇·(k∇T) + Q

  CONSTANT k:
  ∂T/∂t = (k/ρc)∇²T + Q/ρc = α∇²T + f

  where α = k/(ρc) is the THERMAL DIFFUSIVITY.

  DIMENSIONAL ANALYSIS:
  [α] = m²/s    (same units as kinematic viscosity ν = μ/ρ)
  [K(x,t)] = m^{−1}   (in 1D)
  Diffusion length scale: L ~ √(αt)  (characteristic spreading distance)
```

---

## Separation of Variables: Finite Domain

On [0,L] with Dirichlet BCs:

```
  u_t = α·u_xx,  u(0,t) = u(L,t) = 0,  u(x,0) = u₀(x)

  STEP 1: u(x,t) = X(x)T(t)
          T'/αT = X''/X = −λ  (must be constant)

  STEP 2: X eigenvalue problem
          X'' + λX = 0,  X(0) = X(L) = 0
          λ_n = (nπ/L)²,  X_n = sin(nπx/L)

  STEP 3: T equation
          T' + αλ_n T = 0  →  T_n(t) = e^{−αλ_n t}

  STEP 4: Solution
          u(x,t) = Σ_{n=1}^∞ b_n · e^{−α(nπ/L)²t} · sin(nπx/L)

          b_n = 2/L ∫₀ᴸ u₀(x) sin(nπx/L) dx  (Fourier sine coefficients)

  KEY OBSERVATION: Each mode decays exponentially with rate α(nπ/L)².
  HIGH MODES DECAY FASTEST.

  Long-time behavior: u ≈ b₁ · e^{−α(π/L)²t} · sin(πx/L)
  The solution approaches zero dominated by the slowest-decaying fundamental mode.
```

---

## Smoothing Effect

The heat equation instantly smooths any L² initial data:

```
  If u₀ ∈ L²(R) (any square-integrable function — could be rough):

  Then u(x,t) = (K(·,t) * u₀)(x) ∈ C∞(R)  for any t > 0.

  Proof sketch: K(x,t) = 1/√(4παt) e^{−x²/4αt} is C∞ for t>0,
  and convolution with a C∞ function yields a C∞ function.

  FOURIER PERSPECTIVE:
  û(k,t) = K̂(k,t) · û₀(k) = e^{−αk²t} · û₀(k)

  The Gaussian e^{−αk²t} kills all high frequencies (large k) instantly.
  Even if û₀ has polynomially growing high-frequency content,
  multiplying by e^{−αk²t} makes everything decay faster than any polynomial.
  → Infinite differentiability for t > 0.

  BACKWARD HEAT: undo the e^{−αk²t} factor by multiplying by e^{+αk²t}.
  For large k, this blows up exponentially. Hence ill-posedness.
```

---

## Maximum and Comparison Principles

```
  WEAK MAXIMUM PRINCIPLE:

  If u_t ≤ α∇²u in Q_T = Ω × (0,T), then
  max_{Q_T} u = max_Γ u
  where Γ = (Ω × {0}) ∪ (∂Ω × [0,T]) is the parabolic boundary.

  PHYSICAL MEANING:
  Temperature cannot exceed its maximum on the initial time-slice
  or the spatial boundary at any intermediate time.
  Interior local hot spots cannot spontaneously appear.

  COROLLARIES:
  • Uniqueness: two solutions with same BCs/ICs are identical.
  • Comparison: if u₀ ≤ v₀ and boundary data of u ≤ v, then u ≤ v everywhere.
  • Non-negativity: if u₀ ≥ 0 and BCs ≥ 0, then u(x,t) ≥ 0 for all t>0.

  STRONG MAXIMUM PRINCIPLE:
  If u achieves its maximum at any interior point (x₀,t₀) with t₀ > 0,
  then u is constant in Ω × [0,t₀].
  (Extremum in interior forces everything to be constant.)
```

---

## Long-Time Behavior and Spectral Theory

The long-time asymptotics are controlled by the lowest eigenvalue:

```
  For the heat equation on bounded domain Ω with Dirichlet BCs:
  u_t = α∇²u,  u|_{∂Ω} = 0

  Eigenvalue problem:  −∇²φ = λφ in Ω,  φ|_{∂Ω} = 0
  Spectrum: 0 < λ₁ < λ₂ ≤ λ₃ ≤ ... → ∞

  SOLUTION:  u(x,t) = Σ_n c_n e^{−αλ_n t} φ_n(x)

  LONG TIME:  u(x,t) ≈ c₁ e^{−αλ₁ t} φ₁(x)   (if c₁ ≠ 0)

  DECAY RATE: set by first eigenvalue λ₁ = (π/L)² in 1D.
  In general: λ₁ grows as 1/L² — larger domains diffuse more slowly.

  WEYL'S LAW (counting eigenvalues):
  N(λ) = #{n: λ_n ≤ λ} ~ C_n |Ω| λ^{n/2}   as λ → ∞
  The eigenvalue distribution encodes the volume of the domain.
  "Can you hear the shape of a drum?" (Kac, 1966 — partially answered by
  Gordon-Webb-Wolpert 1992: you cannot in general)
```

---

## Nonlinear Diffusion

```
  POROUS MEDIUM EQUATION:  u_t = ∇·(uᵐ ∇u) = Δ(u^{m+1}/(m+1))  (m>0)

  Models: gas flow in porous rock, groundwater, crowd dynamics.

  KEY DIFFERENCE from linear heat equation:
  • Has FINITE SPEED OF PROPAGATION (unlike linear heat)
  • If u₀ ≥ 0 with compact support, the support grows at finite speed
  • BARENBLATT SIMILARITY SOLUTION:
    u(x,t) = t^{−α} [C − k|x|²t^{−2β}]_+^{1/m}
    (+ means take positive part; support is a growing ball)

  FAST DIFFUSION (m < 1):  faster spreading, extinction in finite time
  SLOW DIFFUSION (m > 1):  finite speed of propagation

  P-LAPLACIAN: u_t = ∇·(|∇u|^{p−2}∇u)
  Models: non-Newtonian fluids, image processing (total variation flow at p→1).
```

---

## Black-Scholes Equation (Finance Application)

```
  The Black-Scholes PDE for option pricing:
  V_t + ½σ²S²V_SS + rSV_S − rV = 0

  where V(S,t) = option value, S = stock price, σ = volatility, r = interest rate.

  CHANGE OF VARIABLES:  S = e^x,  τ = T−t,  V = e^{αx+βτ} u
  (with α, β chosen to simplify)

  → Becomes the HEAT EQUATION:  u_τ = ½σ² u_xx

  SOLUTION via heat kernel:
  V(S,t) = e^{−r(T−t)} · E_Q[payoff(S_T) | S_t = S]
  (Expected value under risk-neutral measure Q)

  The fundamental solution of Black-Scholes is the lognormal distribution.
  This is why Black-Scholes is analytically tractable: it reduces to
  the heat equation, which we can solve exactly.

  PATH-DEPENDENCE:
  American options, barrier options → free-boundary problems
  (Stefan problem for the heat equation).
```

---

## Parabolic Systems: Reaction-Diffusion

```
  REACTION-DIFFUSION:  u_t = D∇²u + f(u)

  Single species, bistable:  u_t = u_xx + u(1−u)(u−a)  (0 < a < 1)
  TRAVELING WAVE SOLUTIONS:  u(x,t) = U(x − st)  (wave speed s)
  Models: nerve impulses (FitzHugh-Nagumo), combustion fronts.

  TURING INSTABILITY (two-species):
  [u_t]   [d_u  0] [u_xx]   [f(u,v)]
  [v_t] = [ 0  d_v][v_xx] + [g(u,v)]

  Homogeneous state (ū,v̄) stable to uniform perturbations.
  With diffusion: can be UNSTABLE (diffusion-driven instability).
  → Spatial patterns form spontaneously.
  Turing (1952): mechanism for biological pattern formation
  (stripes on zebra, spots on leopard).

  Key: activator-inhibitor dynamics + inhibitor diffuses much faster.
```

---

## Diffusion Models: The Heat Equation in Generative AI

The forward process of score-based diffusion models (DDPM, Song & Ermon 2019, Ho et al. 2020) **is** the heat equation applied to probability distributions.

```
DIFFUSION MODELS AS HEAT EQUATION
══════════════════════════════════════════════════════════════════════

FORWARD PROCESS (noising):
  dX_t = √(2β(t)) dW_t        (SDE: Brownian motion with schedule β(t))

  Density evolves by Fokker-Planck:
  ∂ₜρ(x,t) = β(t) ∇²ρ(x,t)   ← THIS IS THE HEAT EQUATION on ρ

  t=0: ρ₀ = data distribution (structured)
  t=T: ρ_T ≈ N(0, I)           (Gaussian — all structure diffused away)

  The heat equation smooths: high-frequency detail → low-frequency blur → noise.

REVERSE PROCESS (denoising = generation):
  dX_t = [−β(t) ∇ log p_t(X_t)] dt + √(2β(t)) dW̄_t

  The score function ∇ log p_t(x) is the gradient of the log-density.
  A neural network s_θ(x,t) ≈ ∇ log p_t(x) is trained to approximate it.

  Running the reverse SDE from noise → structured data = GENERATION.

WHY THE HEAT EQUATION MATTERS HERE:
  Forward direction:  well-posed, smoothing, information-destroying
  Backward direction: ILL-POSED (high-frequency modes explode as e^{αk²T})
  ─────────────────────────────────────────────────────────────────────
  The neural network regularizes the ill-posed backward heat equation.
  It learns which modes to amplify and which to suppress.
  Without the score, backward heat = noise amplification (Section above).
  With the learned score, backward heat ≈ structured generation.

TRAINING LOSS:
  L(θ) = E_{t,x₀,ε}[ ‖s_θ(x_t, t) − ∇ log p(x_t | x₀)‖² ]
  where x_t = √(ᾱ_t) x₀ + √(1−ᾱ_t) ε,  ε ~ N(0,I)
  ─────────────────────────────────────────────────────────────────────
  Equivalent: predict the noise ε (DDPM) or predict x₀ directly.
  All three parameterizations are mathematically equivalent.
```

The key insight: **denoising diffusion = solving the heat equation backward using a learned score function**. The forward heat equation destroys structure (well-posed, smoothing). Reversing it amplifies noise (ill-posed). The neural network provides exactly the regularization needed to make the backward direction tractable — it learns which structures to reconstruct from the noise.

This is why backward heat ill-posedness (mode explosion) directly predicts diffusion model failure modes: high-frequency details are hardest to generate because they correspond to the most unstable modes of the reversed heat equation.

---

## Cross-References

- `partial-differential-equations/01-CLASSIFICATION.md` — parabolic well-posedness and smoothing behavior.
- `probability-statistics/04-STOCHASTIC-PROCESSES.md` — Brownian motion and diffusion process interpretation.
- `statistical-mechanics/08-NON-EQUILIBRIUM.md` — irreversible diffusion and entropy production context.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Whether a heat problem is free-space diffusion | Gaussian fundamental solution | Boundaries, variable coefficients, and sources alter the kernel |
| Whether a length scale should grow diffusively | `L ~ sqrt(alpha t)` | Advection, reaction, or anomalous diffusion changes the scaling |
| Whether separation of variables is appropriate | Exponentially decaying eigenmodes | Geometry and boundary conditions determine the eigenbasis |
| What controls long-time behavior | Lowest eigenmode and decay rate `exp(-alpha lambda_1 t)` | Conserved mass or nonhomogeneous forcing can change the asymptotic state |
| Whether backward heat is stable | Reverse the Fourier-mode decay | High-frequency modes grow like `exp(alpha k^2 T)` and amplify noise |
| Whether maxima can form inside the domain | Parabolic maximum principle | The boundary is parabolic: initial slice plus spatial boundary |
| Whether positivity should be preserved | Positivity-preserving heat semigroup | Sources, reactions, or sign-changing boundary data can break it |
| Whether Black-Scholes is a heat equation in disguise | Log/discount change of variables | Financial boundary/payoff conditions carry the modeling assumptions |
| Whether diffusion can create patterns | Turing instability in reaction-diffusion systems | It requires at least coupled species and differential diffusion rates |

---

## Common Confusion Points

**"If the heat equation has infinite propagation speed, doesn't that violate relativity?"**
Yes — the classical heat equation is non-relativistic. The Cattaneo (or hyperbolic heat)
equation adds a relaxation term: τu_tt + u_t = α∇²u, making propagation finite. For most
practical purposes the difference is negligible (thermal relaxation time τ is ~femtoseconds
in metals), but it matters in ultrafast laser physics and cosmological applications.

**"The heat kernel is Gaussian. Is that related to the Central Limit Theorem?"**
Directly. Brownian motion is the limit of a random walk; the heat equation governs the
probability density of Brownian motion. The CLT says the sum of i.i.d. random variables
converges to Gaussian — this is exactly the heat kernel's spreading being Gaussian, and the
semigroup property K(·,t)*K(·,s) = K(·,t+s) corresponds to independent increments.

**"Why do higher eigenmodes decay faster?"**
Eigenvalues λ_n ~ n²(π/L)² grow like n². The decay rate e^{−αλ_n t} ~ e^{−αn²π²t/L²}
grows exponentially in n. Physically: short-wavelength temperature variations have steep
gradients → large Fourier heat flux → rapid equilibration. Long-wavelength modes survive.
This is why warming up a room takes minutes (λ₁ ~ (π/L)² with L~3m, α~2×10⁻⁵) while a
centimeter-scale metal cube equilibrates in seconds.
