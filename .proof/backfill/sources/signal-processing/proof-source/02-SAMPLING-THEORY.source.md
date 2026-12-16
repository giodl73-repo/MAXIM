---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 02-SAMPLING-THEORY.md or promote .proof/backfill/sources/signal-processing/proof-source/02-SAMPLING-THEORY.source.md after review"
proof_original: "02-SAMPLING-THEORY.md"
proof_repair_command: "proof backfill 02-SAMPLING-THEORY.md --output-source .proof/backfill/sources/signal-processing/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:signal-processing:sampling-theory
kind: guide
module: signal-processing
section: signal-processing
title: Sampling Theory - A Layered Guide
status: source-custody
source_custody: partial
current_path: signal-processing/02-SAMPLING-THEORY.md
canonical_path: signal-processing/02-SAMPLING-THEORY.md
backsource_ids: [proof-backfill:signal-processing:02-sampling-theory, git-history:signal-processing:02-sampling-theory]
concepts: [sampling, theory]
root_concepts: [sampling, theory]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Sampling Theory — A Layered Guide

## The Big Picture

A bandlimited signal can be reconstructed exactly from uniform samples taken at more than twice its highest frequency [@signal-processing-source-02].

Sampling converts a continuous-time signal into a discrete-time sequence.
The Nyquist-Shannon theorem tells you exactly what you lose (and don't lose) in this conversion.

```
SAMPLING PIPELINE
══════════════════════════════════════════════════════════════════════

Continuous        Anti-alias    Ideal         Quantizer     Digital
  Signal            Filter      Sampler       (ADC)         Signal
                   (LPF)
  x(t)   ───►  [f < fs/2]  ──►  x[n]=x(nTs)  ──►  xq[n]   ──►  bits

                    │                │               │
                    │                │               │
               Removes content   Samples at      Rounds to
               above Nyquist      rate fs         B bits
               BEFORE aliasing  = 1/Ts          2^B levels

  Reconstruction (DAC):

  bits   ──►  xq[n]  ──►  [Hold]  ──►  [Reconstruct  ──►  x̂(t)
                           (S&H)       filter fLPF<fs/2]

══════════════════════════════════════════════════════════════════════
```

---

## Nyquist-Shannon Sampling Theorem

**Statement**: A bandlimited signal with no frequency content above B Hz can be **perfectly
reconstructed** from samples taken at rate fs ≥ 2B samples/second.

```
FREQUENCY DOMAIN VIEW

x(t) spectrum (bandlimited to B):         After sampling at fs:
                                          Spectrum repeats every fs Hz
      │                                         │
   ───┤   ████                    ████ ... ─────┤─ ... ████ ... ████ ...
      │  ─B   B                         0      fs   2fs
      0       f                         └── if fs>2B, no overlap (good)
                                              if fs<2B, overlap → ALIASING
```

The sampling operation mathematically multiplies x(t) by an impulse train (comb function):

```
p(t) = Σ δ(t - nTs)        (impulse train at rate fs = 1/Ts)
        n

xs(t) = x(t) · p(t) = Σ x(nTs)·δ(t - nTs)

Xs(jω) = (1/Ts) · Σ X(j(ω - k·2π/Ts))   (copies every 2π/Ts radians)
                   k
```

**Perfect reconstruction condition**: No spectral overlap → require fs > 2B.
If met, the original can be recovered with an ideal lowpass filter: H(jω) = Ts for |ω| < π/Ts, 0 otherwise.

---

## Aliasing

When the sampling rate is too low, high frequencies "fold back" and appear as lower frequencies.

```
ALIASING MECHANISM

Signal at frequency f, sampled at fs:

If f = 100 Hz, fs = 400 Hz  → no alias, appears at 100 Hz ✓
If f = 300 Hz, fs = 400 Hz  → alias! appears at |300-400| = 100 Hz  ✗
If f = 500 Hz, fs = 400 Hz  → alias! appears at |500-400| = 100 Hz  ✗

General formula: alias frequency = |f - round(f/fs) · fs|

FOLDING DIAGRAM (fs = 400 Hz, Nyquist = 200 Hz):

      0 Hz  ─────────── 200 Hz ─────────── 400 Hz ─────────── 600 Hz
      ├─────────────────────┤←─────────────┤←─────────────────┤
      DC                Nyquist           fs               3fs/2
      Signals here appear  These fold back to [0, 200 Hz]
      correctly            as aliases
```

**Prevention**: Anti-alias filter (AAF) — lowpass filter with cutoff at fs/2 — applied
BEFORE sampling. This is a hard requirement, not optional.

**Audio example**: CD audio: fs = 44,100 Hz → Nyquist = 22,050 Hz → AAF must attenuate
everything above ~20 kHz before the ADC samples.

---

## Quantization

Real ADCs also quantize amplitude into discrete levels.

```
QUANTIZATION ERROR

B-bit ADC:  2^B quantization levels
Full-scale voltage range: ±Vfs

Quantization step: Δ = 2·Vfs / 2^B

Quantization error: -Δ/2 ≤ e[n] ≤ +Δ/2 (uniform distribution)

Quantization noise power: σ²_q = Δ²/12 = (2·Vfs)² / (12·2^{2B})

SQNR (signal-to-quantization-noise ratio) for full-scale sine:
SQNR ≈ 6.02B + 1.76 dB

Rule of thumb: each additional bit ≈ 6 dB improvement in dynamic range
```

| ADC Bits | SQNR (ideal) | Dynamic Range | Typical Use |
|----------|-------------|---------------|-------------|
| 8 | ~50 dB | 256 levels | Low-cost audio, video |
| 12 | ~74 dB | 4,096 levels | Instrumentation |
| 16 | ~98 dB | 65,536 levels | CD audio, high-quality |
| 24 | ~146 dB | 16M levels | Studio recording (noise floor limits at ~120 dB) |

---

## Oversampling and Noise Shaping

Sampling above the Nyquist rate spreads quantization noise over a wider band.

```
OVERSAMPLING BENEFIT

Sample at M × fs (oversampling ratio = M):

Quantization noise power is fixed (σ²_q),
but it's now spread over [0, M·fs/2] instead of [0, fs/2].

After digital lowpass filter keeping [0, fs/2]:

Noise in band = σ²_q / M

SNR improvement = 10·log₁₀(M) dB ≈ 3 dB per doubling of sample rate
(adding 1 effective bit requires 4× oversampling)
```

**Noise shaping** (sigma-delta): Push quantization noise out of the signal band
by feeding quantization error back through a loop filter. Enables 1-bit ADCs with
very high oversampling to achieve 16-24 bit equivalent SQNR in the audio band.

```
SIGMA-DELTA MODULATOR (1-bit)

         .--------------------------------------.
         |                                      |
x(t) ---►+--► [Loop filter H(z)] --► [1-bit] --►+--► Digital stream
         ^-                                          (at M·fs)
         |
         '------- feedback ---------------------'

Quantizer noise E(z) sees transfer function: NTF(z) = 1 - H(z)
Design H(z) as integrator → NTF = highpass → noise shaped away from DC
```

---

## ADC/DAC Architecture Overview

```
ADC TYPES vs SPEED/RESOLUTION TRADE-OFF

Speed (samples/sec)
│
│  GS/s  Flash ADC ────────────────────────────────────────────●
│        (comparator array, 2^B comparators for B bits)
│        Fastest; limited to ~8 bits; ultrasound/radar
│
│  MS/s  SAR ADC   ──────────────────────────────●
│        (successive approximation register)
│        Mid-speed, mid-resolution; best efficiency
│        Dominant in microcontrollers, IoT sensors
│
│  kS/s  Delta-Sigma ──────────────────────────●
│        (1-bit oversampling + noise shaping)
│        High resolution (up to 24 bit)
│        Audio, industrial instrumentation, ΔΣ ADC
│
└──────────────────────────────────────────────────────────────►
   Low resolution (8-bit)                     High resolution (24-bit)
```

---

## DAC and Reconstruction

The DAC output is a staircase (zero-order hold), not a smooth curve.

```
ZERO-ORDER HOLD EFFECT

Digital samples: ─●──●──●──●──●──
Ideal D/A:       ─/──/──/──/──/── (impulse train, then filter)
ZOH output:      ─████████████─── (holds each sample until next)

ZOH introduces spectral shaping: H_ZOH(f) = Ts·sinc(f·Ts)·e^{-jπfTs}

This attenuates high frequencies — reconstruction filter must compensate
(inverse sinc pre-emphasis) for flat frequency response.
```

---

## Cross-References

- `signal-processing/01-FOURIER-ANALYSIS.md` — bandlimits and spectral replicas are Fourier-domain facts.
- `signal-processing/03-FILTERS.md` — anti-alias and reconstruction filters are sampling-system boundaries.
- `information-theory/02-SOURCE-CODING.md` — quantized samples become symbols for compression and transmission.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Whether audio sample rate is sufficient | 44.1 kHz or 48 kHz for 20 kHz audio | Real anti-alias filters need transition-band margin |
| Whether exactly `2B` sampling works | Use `fs > 2B` plus filter margin | Equality is a mathematical edge case, not an engineering target |
| Whether analog anti-aliasing is too hard | Oversample then digitally decimate | Oversampling moves complexity into digital filtering |
| Whether high-resolution audio conversion is needed | Sigma-delta ADC architecture | Resolution comes from oversampling/noise shaping, not instantaneous precision |
| Whether instrumentation needs speed/resolution balance | SAR ADC | Front-end bandwidth and aperture jitter can dominate |
| Whether GS/s capture is required | Flash ADC | Speed trades off resolution, power, and cost |
| Whether quantization noise is audible or correlated | Dither before quantization | Dither raises noise floor to linearize quantization error |

---

## Common Confusion Points

**"Nyquist rate" vs. "Nyquist frequency"**: Nyquist rate = 2B (minimum sample rate for bandwidth B).
Nyquist frequency = fs/2 (maximum representable frequency for a given sample rate). Different things.

**Anti-aliasing happens BEFORE ADC, not after**: Once aliased, the information is destroyed.
No digital filter can un-alias. The AAF must be analog.

**Oversampling + decimation is ubiquitous**: Modern ADCs sample at 64–512× the audio rate,
apply a digital filter, then downsample. This relaxes the analog AAF requirements from
brick-wall to gentle rolloff, and gets noise shaping for free.

**Nyquist is for bandlimited signals**: If your signal isn't bandlimited (it has infinite bandwidth
in theory, like a square wave), you're always aliasing. Square waves, sharp edges, anything with
discontinuities has infinite bandwidth and can't be perfectly sampled. Real systems just
pre-filter (which distorts the edges).

**Compressed sensing (sub-Nyquist sampling):** Nyquist is tight for arbitrary bandlimited signals. But if the signal is **sparse** in some basis (only K out of N coefficients are nonzero), you can recover it from M ≈ O(K log(N/K)) random measurements — far fewer than N. The key conditions: the measurement matrix Φ satisfies the Restricted Isometry Property (RIP), and the sparsity basis is incoherent with the measurement basis. Recovery via L1 minimization (basis pursuit): min ||x||₁ subject to Φx = y, which is a convex program solvable by standard methods. Applications: MRI acceleration (4-8× fewer k-space samples), single-pixel camera, cognitive radio spectrum sensing. This is one of the most important results in applied mathematics since 2006 (Candès-Romberg-Tao, Donoho).
