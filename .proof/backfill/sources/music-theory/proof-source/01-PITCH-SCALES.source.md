---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 01-PITCH-SCALES.md or promote .proof/backfill/sources/music-theory/proof-source/01-PITCH-SCALES.source.md after review"
proof_original: "01-PITCH-SCALES.md"
proof_repair_command: "proof backfill 01-PITCH-SCALES.md --output-source .proof/backfill/sources/music-theory/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:music-theory:pitch-scales
kind: guide
module: music-theory
section: music-theory
title: Pitch and Scales
status: source-custody
source_custody: partial
current_path: music-theory/01-PITCH-SCALES.md
canonical_path: music-theory/01-PITCH-SCALES.md
backsource_ids: [proof-backfill:music-theory:01-pitch-scales, git-history:music-theory:01-pitch-scales]
concepts: [pitch, scales]
root_concepts: [pitch, scales]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Pitch & Scales

## The Big Picture: From Frequency to Scale

```
FREQUENCY SPACE                 PITCH CLASS SPACE (12-TET)
────────────────────────        ──────────────────────────────────
Continuous (R⁺)                 Discrete (Z₁₂)

261.63 Hz ──→ C₄ (middle C)     C  = 0
277.18 Hz ──→ C♯₄/D♭₄           C♯ = 1
293.66 Hz ──→ D₄                 D  = 2
...                              ...
440.00 Hz ──→ A₄ (tuning ref)    A  = 9
523.25 Hz ──→ C₅                 C  = 0  (same pitch class, one octave up)

Rule: each semitone = multiply by ¹²√2 = 1.05946...
      each octave   = multiply by 2 (= 12 semitones × 1.05946¹² = 2.000)
```

**Pitch class:** Strip octave information. C₄ and C₅ are the same pitch class (0). Z₁₂ is the natural algebraic structure: 12 elements, addition mod 12.

**Notation used in this guide:**

| Symbol | Meaning | Why it matters |
|---|---|---|
| `C♯` / `D♭` | enharmonic spellings | Same piano key in 12-TET, different harmonic function |
| `C₄`, `A₄`, `C₅` | pitch with octave number | Octave information retained; A₄ is the 440 Hz reference |
| `C = 0` in `Z₁₂` | pitch class | Octave stripped; arithmetic is mod 12 |
| `f₀` | reference frequency | Formula anchor, usually A₄ = 440 Hz |
| `n` | semitone offset | Positive above `f₀`, negative below |
| `M/m/P/aug/dim` | interval quality | Major, minor, perfect, augmented, diminished |

---

## 12-TET Mathematics

In twelve-tone equal temperament, each semitone multiplies the frequency by the twelfth root of two [@music-mit-temperament].

### The Fundamental Formula

```
f(n) = f₀ × 2^(n/12)

where:
  f₀ = reference frequency (A₄ = 440 Hz by ISO 16)
  n  = number of semitones above/below f₀
  (negative n = below reference)

Examples:
  A₄  = 440 × 2^(0/12)  = 440.00 Hz
  A♯₄ = 440 × 2^(1/12)  = 466.16 Hz
  B₄  = 440 × 2^(2/12)  = 493.88 Hz
  C₅  = 440 × 2^(3/12)  = 523.25 Hz
  A₃  = 440 × 2^(-12/12) = 220.00 Hz  (one octave below)
  A₅  = 440 × 2^(12/12)  = 880.00 Hz  (one octave above)
```

**Why 12?** The choice of 12 divisions per octave is a rational approximation problem. We want log₂(3/2) = 0.58496... (the just fifth as a fraction of an octave) to be well approximated by p/q where q divisions produce a near-pure fifth at the p-th step. The continued-fraction convergents of 0.58496... = [0; 1, 1, 2, 2, 3, 1, 5, 2, ...] give denominators 1, 2, 5, **12**, 29, 41, 53... Each is the next-better equal temperament. 7/12 = 0.58333 (error 0.28%) — 12 is the smallest system where the fifth approximation is imperceptible. 53-TET is even better (31/53 = 0.58491, error 0.01%) but impractical for keyboard instruments.

### Cents

A **cent** = 1/100 of a semitone. 1200 cents per octave. Useful for measuring deviation from 12-TET:

```
Cents from A₄: c = 1200 × log₂(f / 440)

JI perfect fifth above A₄: 440 × 3/2 = 660 Hz
  c = 1200 × log₂(660/440) = 1200 × log₂(1.5) = 701.96 cents
12-TET fifth (E₅):  7 semitones = 700 cents
Deviation: 1.96 cents flat (inaudible in most contexts)
```

---

## The Interval Table

| Name | Semitones | Abbreviation | JI ratio | Example (from C) |
|------|-----------|--------------|----------|-----------------|
| Unison | 0 | P1 | 1:1 | C–C |
| Minor second | 1 | m2 | 16:15 | C–D♭ |
| Major second | 2 | M2 | 9:8 | C–D |
| Minor third | 3 | m3 | 6:5 | C–E♭ |
| Major third | 4 | M3 | 5:4 | C–E |
| Perfect fourth | 5 | P4 | 4:3 | C–F |
| Tritone (dim5/aug4) | 6 | TT | 45:32 / √2:1 | C–F♯/G♭ |
| Perfect fifth | 7 | P5 | 3:2 | C–G |
| Minor sixth | 8 | m6 | 8:5 | C–A♭ |
| Major sixth | 9 | M6 | 5:3 | C–A |
| Minor seventh | 10 | m7 | 16:9 | C–B♭ |
| Major seventh | 11 | M7 | 15:8 | C–B |
| Octave | 12 | P8 | 2:1 | C–C |

**Interval quality taxonomy:**

```
PERFECT intervals: P1, P4, P5, P8  → can be augmented or diminished
  (no "major" or "minor" version)

MAJOR/MINOR intervals: 2nd, 3rd, 6th, 7th
  major → one semitone up → augmented
  major → one semitone down → minor
  minor → one semitone down → diminished

AUGMENTED: one semitone wider than major or perfect
DIMINISHED: one semitone narrower than minor or perfect
DOUBLY-AUG/DIM: two semitones wider/narrower (rare, in chromatic harmony)
```

**Inversion rule:** interval numbers add to 9; semitone counts add to 12.
Quality flips according to a separate rule.

| Original | Inversion | Number Rule | Semitone Rule | Quality Rule |
|----------|-----------|-------------|---------------|--------------|
| M3 (C→E, 4 st) | m6 (E→C, 8 st) | 3 + 6 = 9 | 4 + 8 = 12 | major ↔ minor |
| m3 (C→E♭, 3 st) | M6 (E♭→C, 9 st) | 3 + 6 = 9 | 3 + 9 = 12 | minor ↔ major |
| P5 (C→G, 7 st) | P4 (G→C, 5 st) | 5 + 4 = 9 | 7 + 5 = 12 | perfect ↔ perfect |
| aug4 (C→F♯, 6 st) | dim5 (F♯→C, 6 st) | 4 + 5 = 9 | 6 + 6 = 12 | augmented ↔ diminished |

So the shortcut is: **number to 9, semitones to 12, quality flips by family**.

---

## Major Scale Construction

### The WWHWWWH Pattern

```
W = Whole step (2 semitones)
H = Half step  (1 semitone)

Pattern: W W H W W W H
         _ _ _ _ _ _ _
Degree:  1 2 3 4 5 6 7 (8=octave)

C major:
C   D   E   F   G   A   B   C
 W   W   H   W   W   W   H

Semitones from root:
0   2   4   5   7   9   11  12
```

### Scale Degree Names

| Degree | Roman | Name | Function |
|--------|-------|------|----------|
| 1 | I | Tonic | Home, stability |
| 2 | II | Supertonic | One above tonic |
| 3 | III | Mediant | Midpoint T→D |
| 4 | IV | Subdominant | Pre-dominant |
| 5 | V | Dominant | Strongest tension → I |
| 6 | VI | Submediant | Relative minor root |
| 7 | VII | Leading tone | Half-step to tonic (strong pull) |

**Leading tone:** The major 7th (11 semitones from tonic) is only one semitone below the tonic — creates the strongest melodic/harmonic resolution. This is why the raised 7th appears in harmonic minor (see below).

---

## All 12 Major Scales

```
KEY    SHARPS/FLATS    SCALE PITCHES
───────────────────────────────────────────────────────────
C      (none)          C  D  E  F  G  A  B
G      1♯ (F♯)         G  A  B  C  D  E  F♯
D      2♯ (F♯C♯)       D  E  F♯ G  A  B  C♯
A      3♯              A  B  C♯ D  E  F♯ G♯
E      4♯              E  F♯ G♯ A  B  C♯ D♯
B      5♯              B  C♯ D♯ E  F♯ G♯ A♯
F♯/G♭  6♯/6♭ (pivot)   F♯ G♯ A♯ B  C♯ D♯ E♯ / G♭ A♭ B♭ C♭ D♭ E♭ F
D♭     5♭              D♭ E♭ F  G♭ A♭ B♭ C
A♭     4♭              A♭ B♭ C  D♭ E♭ F  G
E♭     3♭              E♭ F  G  A♭ B♭ C  D
B♭     2♭ (B♭E♭)       B♭ C  D  E♭ F  G  A
F      1♭ (B♭)         F  G  A  B♭ C  D  E
```

**Memory aid for sharps order:** F C G D A E B (Father Charles Goes Down And Ends Battle)
**Memory aid for flats order:** B E A D G C F (Battle Ends And Down Goes Charles' Father) — reverse of sharps

**Sharp keys:** The new sharp is always the leading tone of the new key.
**Flat keys:** The new flat is always the 4th degree of the new key.

---

## Relative and Parallel Minor

### Relative Minor (same notes, different center)

Every major key has a **relative minor** sharing identical key signature, centered on scale degree 6:

```
C major:    C  D  E  F  G  A  B  C
                              ↑
                         start here
A natural minor: A  B  C  D  E  F  G  A
```

| Major | Relative Minor |
|-------|---------------|
| C | a |
| G | e |
| D | b |
| A | f♯ |
| E | c♯ |
| B | g♯ |
| F | d |
| B♭ | g |
| E♭ | c |
| A♭ | f |
| D♭ | b♭ |
| G♭ | e♭ |

### Parallel Minor (same tonic, different notes)

C major and C minor share the same tonic (C) but differ in scale content:

```
C major:         C  D  E  F  G  A  B   (no flats)
C natural minor: C  D  E♭ F  G  A♭ B♭  (3 flats: E♭, A♭, B♭)

Three notes differ: ♭3, ♭6, ♭7
```

---

## The Three Forms of Minor

The natural minor (Aeolian mode) has a problem: the 7th degree is a whole step below the tonic, creating a weak resolution. Solutions:

```
NATURAL MINOR:   W H W W H W W
Pattern:         1  2  ♭3  4  5  ♭6  ♭7  8
Example (A):     A  B  C   D  E  F   G   A

HARMONIC MINOR:  W H W W H aug2 H
Pattern:         1  2  ♭3  4  5  ♭6  7   8   (raise ♭7 to 7)
Example (A):     A  B  C   D  E  F   G♯  A
Unique feature: augmented second between ♭6 and ♯7 (1.5 steps)
Purpose: restores leading tone (G♯ → A) for V7 chord (E-G♯-B-D)

MELODIC MINOR:   W H W W W W H (ascending)
Pattern (asc):   1  2  ♭3  4  5  6   7   8   (raise both ♭6 and ♭7)
Pattern (desc):  8  ♭7  ♭6  5  4  ♭3  2   1   (descend as natural minor)
Example (A asc): A  B  C   D  E  F♯  G♯  A
Purpose: eliminates aug2 in melody while preserving leading tone
Jazz note: jazz melodic minor uses the ascending form in both directions
```

**When each appears:**
- Natural minor: diatonic harmony in minor, Aeolian mode feel
- Harmonic minor: V7 chord in minor keys (the raised 7th is essential)
- Melodic minor: ascending lines to the tonic; jazz theory (jazz minor = ascending melodic always)

---

## Interval Recognition Framework

Quick identification: intervals can be calculated from the major scale.

```
TRICK: All intervals measured from scale degree 1 of the MAJOR scale
       are either MAJOR (2, 3, 6, 7) or PERFECT (1, 4, 5, 8).

To identify an interval:
1. Name the lower note
2. Count the letter-name span (C to E = 3rd; C to G = 5th)
3. Check if upper note is in the lower note's major scale
   → YES: it's major (if 2/3/6/7) or perfect (if 1/4/5/8)
   → one semitone below major → minor
   → one semitone above major → augmented
   → one semitone below perfect → diminished
   → one semitone above perfect → augmented
```

Example: C to E♭
1. Lower note = C, upper = E♭, span = 3rd
2. C major has E♮ (major third)
3. E♭ is one semitone below E♮ → minor third ✓

---

## Decision Cheat Sheet

| I want to... | Use this |
|--------------|----------|
| Find a note n semitones above f₀ | f₀ × 2^(n/12) |
| Express deviation from 12-TET | Cents = 1200 × log₂(f₁/f₂) |
| Build any major scale | Start on root, apply WWHWWWH |
| Find relative minor | Go to scale degree 6 of the major |
| Find parallel minor | Same tonic, lower ♭3 ♭6 ♭7 |
| Get V7 in minor | Use harmonic minor (raised 7th) |
| Smooth ascending line to tonic in minor | Melodic minor ascending |
| Remember sharps order | F C G D A E B |
| Remember flats order | B E A D G C F |
| Identify interval | Count letter-names, check against major scale |

---

## Common Confusion Points

**"C♯ minor" vs "D♭ major":** C♯ major (7 sharps) and D♭ major (5 flats) sound identical on piano but are spelled differently. Choose the spelling that gives simpler notation in context (D♭ major is preferred over C♯ major because 5 flats is simpler than 7 sharps; but C♯ minor is standard while D♭ minor has 8 flats — impractical, so C♯ minor is always used).

**Tritone = exactly half an octave:** 6 semitones. The only interval that divides the octave equally. F to B (or F♯ to C) — maximally dissonant in tonal music, the "diabolus in musica." Also the basis for tritone substitution in jazz (see 09).

**"The 7th degree" ambiguity:** "7th" can mean:
- The natural seventh of the scale (M7 = 11 semitones, e.g., B in C major)
- The added 7th in a chord context (e.g., the B♭ in C7 = dominant 7th = m7 above root)
- The scale degree VII (in Roman numerals)
Context determines which is meant.

**Octave numbering:** Middle C is C₄. A₄ = 440 Hz. Octave numbers change at C (not at A): B₃ is below C₄, not above it. B₄ is above C₄.

---

## Cross-References

| If you need... | Go to |
|---|---|
| The acoustic and psychoacoustic foundation for pitch | [Music Theory Overview](00-OVERVIEW.md) |
| Modes after major/minor scale construction | [Modes & Pentatonic](02-MODES-PENTATONIC.md) |
| How pitch materials become chord function | [Harmony & Chords](04-HARMONY-CHORDS.md) |
| Voice-leading consequences of intervals | [Voice Leading & Counterpoint](05-VOICE-LEADING-COUNTERPOINT.md) |
| Jazz/20th-century extensions of scales and pitch sets | [20th Century & Jazz](09-20TH-CENTURY-JAZZ.md) |
