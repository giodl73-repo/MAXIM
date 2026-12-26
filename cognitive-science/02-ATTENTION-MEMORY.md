---
maxim_schema: maxim.frontmatter.v1
id: maxim:cognitive-science:attention-memory
kind: guide
module: cognitive-science
section: cognitive-science
title: Attention and Memory - Cognitive Science
status: source-custody
source_custody: partial
current_path: cognitive-science/02-ATTENTION-MEMORY.md
canonical_path: cognitive-science/02-ATTENTION-MEMORY.md
backsource_ids: [proof-backfill:cognitive-science:02-attention-memory, git-history:cognitive-science:02-attention-memory]
concepts: [attention, memory]
root_concepts: [attention, memory]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Attention and Memory — Cognitive Science

## The Big Picture

Attention determines what gets processed deeply; memory determines what persists. They are deeply intertwined — attention gates entry into working memory, working memory sustains attention, and long-term memory shapes what attention selects.

```
+------------------------------------------------------------------+
|  ATTENTION AND MEMORY: THE PIPELINE                              |
+------------------------------------------------------------------+
|                                                                  |
|  SENSORY INPUT                                                   |
|       |                                                          |
|       v                                                          |
|  SENSORY REGISTERS (iconic ~250ms / echoic ~2-4s)               |
|       |                                                          |
|       | ← ATTENTION SELECTS ←─────────────────────────+        |
|       v                                               |         |
|  WORKING MEMORY (active, limited capacity)            |         |
|       |    ← Long-term knowledge shapes WM ──────────-+         |
|       v                                                          |
|  LONG-TERM MEMORY (vast, persistent)                             |
|       |                                                          |
|       v                                                          |
|  BEHAVIOR / RESPONSE                                             |
+------------------------------------------------------------------+
```

---

## Attention — The Selection Problem

The brain has limited processing capacity. The signal reaching the senses far exceeds what can be processed deeply. **Attention** is the set of mechanisms that selects, prioritizes, and amplifies some signals at the expense of others.

**The cocktail party problem** (Cherry 1953): How do you follow one conversation in a noisy room full of conversations? Subjects wearing headphones could shadow (repeat aloud) one ear's message while ignoring the other. They retained almost nothing of the unattended message — but they noticed their own name, and they noticed the message switching from speech to tones.

---

## Bottleneck Models of Attention

Three classic models, each locating the "bottleneck" at a different point in processing:

```
BROADBENT (1958)          TREISMAN (1964)         DEUTSCH-NORMAN (1963)
Early Selection           Attenuation             Late Selection

Sensory buffer            Sensory buffer          Sensory buffer
    |                         |                       |
 [FILTER]                 [ATTENUATOR]            Full analysis
 (physical                (reduces signal          of all inputs
  features:               of unattended             |
  location,               channel, doesn't      [SELECTION]
  pitch)                  eliminate it)          at response
    |                         |                  selection stage
Only attended            Attended + weak            |
input analyzed           unattended processed    One output
    |                         |
    v                         v
Response                  Response
```

| Model | Bottleneck location | Key evidence | Problem |
|-------|--------------------|--------------|---------|
| Broadbent | Early (physical) | Shadowing: lose unattended meaning | Own name heard on unattended channel — can't be if filtered early |
| Treisman | Early-ish (attenuated) | Relevant words on unattended channel break through | More complex architecture needed |
| Deutsch-Norman | Late (semantic) | Semantic processing of unattended input | Capacity wasted analyzing everything |

**Lavie's Load Theory** (1995+): The correct model depends on **perceptual load**:
- *High perceptual load* in attended task → no capacity left for unattended stimuli → early selection
- *Low perceptual load* → spare capacity processes unattended stimuli → late selection
- Both Broadbent and Deutsch-Norman are right under different conditions.

---

## Feature Integration Theory (Treisman & Gelade 1980)

Feature integration theory proposed that the visual system initially registers features in parallel and uses focused attention to combine them into representations of objects [@treisman-gelade-feature-integration].

How do you find a red vertical bar among red horizontal bars and blue vertical bars? You need to *bind* features (color + orientation) — they don't come pre-bound.

```
PREATTENTIVE FEATURES (pop out in parallel — free):
  Color    Orientation    Motion    Size    Curvature
  Can search entire field simultaneously
  "Red thing" pops out regardless of distractors

CONJUNCTIONS (require serial attention — costly):
  "Red AND vertical" requires binding features
  Search time ∝ number of distractors (serial scan)
```

**Feature maps** → a **master map of locations** ← attention spotlight binds features at attended location.

**Illusory conjunctions**: Briefly presented colored shapes under divided attention → subjects report seeing combinations that didn't appear (red circle + blue square → blue circle). Attention failure produces incorrect bindings.

---

## The Attentional Blink

In Rapid Serial Visual Presentation (RSVP) at ~10 items/second:
- Detect T1 (first target) ✓
- Detect T2 if presented 200–500ms after T1 → severe impairment
- T2 at lag 1 (immediately after T1) is spared ("lag-1 sparing")
- T2 at lag 8+ fully recoverable

**Interpretation**: After processing T1, the "gate" to working memory is closed for ~500ms while T1 is consolidated. T2 arrives during this refractory period and is lost.

```
Time: 0ms  100ms  200ms  300ms  400ms  500ms  600ms  700ms
Items: X    X    [T1]   X    [T2?]   X     X    [T2?]
                  ↑                   ↑                 ↑
             Gate opens         Blink zone          Gate re-opens
             T1 enters WM       T2 missed            T2 seen
```

Reveals: **conscious perception is gated**, not continuous. You can miss things you're looking for.

---

## Spatial Attention — Posner Cueing

**Covert vs overt attention**: You can attend to a location without moving your eyes (covert). Your eyes and attention are partially decoupled.

**Posner cueing paradigm** (1980):
```
  1. Fixation point +
  2. Cue (arrow left/right, or peripheral flash)
  3. Target appears at cued or uncued location

  VALID cue (80%): target at cued location → faster RT
  INVALID cue (20%): target at uncued location → slower RT

  PERIPHERAL cue: capture attention even if not predictive
  (exogenous / reflexive / bottom-up)

  CENTRAL arrow: only helps if predictive
  (endogenous / voluntary / top-down)
```

**Spotlight metaphor**: Attention is a spotlight — enhances processing at attended location, relative suppression elsewhere. But the spotlight isn't homogeneous; the *gradient* of attention can be modified (zoom lens model).

---

## Engineering Bridge: Working Memory as Cache Architecture

```
BADDELEY'S WM COMPONENT            CACHE ARCHITECTURE EQUIVALENT
──────────────────────────────────────────────────────────────────────────────
Phonological loop                   L1 cache (instruction-side)
  ~2 sec of speech, serial access     Small, fast, serial access
  Articulatory rehearsal = refresh    Write-back loop to keep lines hot
  Decay if not refreshed (~2s)        Eviction on timeout / LRU

Visuospatial sketchpad              L1 cache (data-side) / GPU VRAM
  Separate address space from         Separate memory-mapped region
  verbal; spatial + visual            Different bus, different format
  ~4 items                            Limited line count

Central executive                   Cache controller / scheduler
  Allocates attention, coordinates    Arbitrates bus access, handles
  Does NOT store — it schedules       coherence protocol, prioritizes
  Frontal cortex                      requests between subsystems

Episodic buffer                     L2 cache / TLB
  Integrates across subsystems        Unified, slightly slower
  Binds WM content with LTM           Bridges fast local + slow backing
  Added in 2000 revision              store

Long-term memory                    Main memory (DRAM) / disk
  Vast, persistent, slow retrieval    High capacity, high latency
  Retrieval = cache miss penalty      Access time >> cache hit time
```

The capacity limit (~3-4 chunks without rehearsal) maps to cache line count. Chunking is compression — an expert's chunk packs more information per cache line by exploiting LTM-resident codebooks (like a dictionary-based compression scheme). This is why expertise doesn't expand WM capacity; it increases information density per slot.

## Working Memory — Baddeley & Hitch

The Atkinson-Shiffrin "modal model" (1968) had a simple short-term store. Baddeley & Hitch (1974) showed it was actually a multi-component system — the **working memory model**.

```
+------------------------------------------------------------------+
|  WORKING MEMORY (Baddeley 1974, revised 2000)                    |
+------------------------------------------------------------------+
|                                                                  |
|              CENTRAL EXECUTIVE                                   |
|         (attention + control + coordination)                     |
|         Frontal cortex                                           |
|              /           \           \                           |
|             /             \           \                          |
|  PHONOLOGICAL LOOP    VISUOSPATIAL    EPISODIC BUFFER            |
|  (inner speech)        SKETCHPAD      (integrated episodes,      |
|  ~2 seconds of         (visual+        binds WM with LTM)        |
|   speech rehearsal)     spatial)       Added in 2000 revision    |
|  Broca's area           Parietal                                 |
|  + premotor             cortex                                   |
+------------------------------------------------------------------+
          ↕                    ↕                    ↕
                    LONG-TERM MEMORY
```

**The four components**:

| Component | Function | Capacity | Evidence |
|-----------|----------|----------|---------|
| **Phonological loop** | Verbal/acoustic rehearsal | ~2 sec speech | Articulatory suppression + word length effects |
| **Visuospatial sketchpad** | Spatial + visual information | ~4 items | Separate from verbal; mental rotation |
| **Central executive** | Coordinates, controls, allocates | Very limited | Frontal lobe damage = executive dysfunction |
| **Episodic buffer** | Integrates WM with LTM; binds features | ~4 episodes | Explains how WM and LTM interact |

**Capacity**: Miller's "magical number 7" (1956) measured digit span, which benefits from rehearsal. The "true" WM capacity without rehearsal is ~**3–4 chunks** (Cowan 2001). What counts as a chunk depends on long-term knowledge.

---

## Long-Term Memory — Taxonomy

```
LONG-TERM MEMORY
├── DECLARATIVE (explicit — conscious access)
│   ├── EPISODIC — personal events, autobiography
│   │   "I had lunch at the Pike Place Market in 2019"
│   │   Hippocampus-dependent
│   └── SEMANTIC — general knowledge, facts
│       "The capital of France is Paris"
│       Neocortex; survives hippocampal damage
└── NONDECLARATIVE (implicit — no conscious access)
    ├── PROCEDURAL — skills, habits
    │   Riding a bike, touch typing
    │   Basal ganglia + cerebellum
    ├── PRIMING — facilitated processing from prior exposure
    │   Implicit word completion, repetition priming
    │   Neocortex
    └── CONDITIONING
        Classical (amygdala) + instrumental (basal ganglia)
```

**Dissociation evidence (H.M. — patient Henry Molaison)**:
- Bilateral hippocampectomy (1953) for epilepsy
- Result: dense anterograde amnesia (can't form new episodic memories)
- But: intact working memory, intact procedural learning (mirror drawing), intact semantic memory for pre-surgical knowledge
- Demonstrates: episodic memory ≠ procedural ≠ WM — these are dissociable systems

---

## Encoding — Levels of Processing

**Craik & Lockhart (1972)**: Memory depth is determined by how deeply material is *processed*, not by the "store" it's in.

```
SHALLOW ──────────────────────────────────────► DEEP
  Structural      Phonological      Semantic
  (appearance)    (sound)           (meaning)

  "Is the word    "Does it          "Does it fit:
  in capital       rhyme with        'The ___
  letters?"        'hat'?"           jumped'"?

  Worse retention ──────────────────► Better retention
```

**Elaborative vs maintenance rehearsal**:
- Maintenance: repeat "7481" over and over → doesn't improve long-term retention
- Elaborative: link to meaning, create associations → much better retention

**Implication for software engineering**: Code review is elaborative rehearsal. Reading docs is maintenance rehearsal. Testing/writing code is elaborative. This is why teaching or writing documentation about something improves your own understanding.

**Transformer attention parallel**: Treisman's feature integration — a serial spotlight that binds features at an attended location — bears a loose structural resemblance to the query-key-value attention mechanism: the query selects relevant locations, keys index the feature maps, and values provide the content to be bound. But the resemblance is shallow. Cognitive attention is serial, capacity-limited, and produces binding errors (illusory conjunctions) under divided attention. Transformer self-attention is globally parallel, computes soft weights over *all* positions simultaneously, and has no capacity bottleneck. The naming is historical; the mechanisms are fundamentally different. See `08-COMPUTATIONAL-MODELS.md` for the detailed disambiguation.

---

## Forgetting — Ebbinghaus and Interference

**Ebbinghaus forgetting curve** (1885): Retention of nonsense syllables over time. Exponential decay:
```
100% |*
     | \
  50% |  \
     |   \*
  25% |    \  *
     |     \    *  *  *
   0% +--+--+--+--+------→ time
      1h 1d 2d 1w  1mo
```

**Spacing effect**: Forgetting is NOT just a problem. It is *necessary* for spacing to help. Reactivating a memory when it has partially faded strengthens it more than re-studying while still fresh. **Distributed practice beats massed practice** (see 09-APPLIED-BRIDGE.md).

**Interference theory** — forgetting as competition between memories:
- **Proactive interference (PI)**: Old learning interferes with new. Why it's hard to memorize a new phone number when you've had the same number for years.
- **Retroactive interference (RI)**: New learning disrupts old. Learning a new programming language syntax can initially interfere with the old one.

---

## False Memory — Loftus

Memory is not a recording. It is **reconstructive** — filled in from knowledge, expectations, and post-event information.

**Misinformation effect** (Loftus & Palmer 1974):
- Subjects watch car accident video
- Question 1: "How fast were the cars going when they *smashed*?" vs "*contacted*?"
- *Smashed* → higher speed estimates, and one week later: more likely to report (non-existent) broken glass
- Post-event questions *alter* the memory, not just the report

**Lost in the mall study** (Loftus & Pickrell 1995):
- Experimenters convinced ~25% of subjects they had been *lost in a mall as a child* (a false event, verified with family)
- Subjects developed rich, confident false memories
- Demonstrates: entire *events* can be implanted

**Reconsolidation** (Nader et al. 2000):
- Memories become labile when *reactivated* — they must be reconsolidated
- Window to modify: briefly reactivate memory, introduce misinformation before reconsolidation completes
- Clinical implication: exposure therapy + reconsolidation blockers for PTSD
- Mechanism: protein synthesis inhibition post-reactivation erases the memory

---

## Cross-References

- `cognitive-science/01-PERCEPTION.md` — perceptual inputs attention selects from.
- `cognitive-science/03-REASONING-JUDGMENT.md` — memory and attention as reasoning constraints.
- `media-studies/08-ALGORITHMS.md` — attention capture in algorithmic media systems.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Why an unattended channel disappears | Broadbent early selection or Lavie high-load capacity consumption | The right model depends on perceptual load and task demands. |
| Why a name cuts through background conversation | Treisman attenuation model | Unattended signals are weakened, not always blocked; personal relevance lowers threshold. |
| Why an obvious gorilla goes unnoticed | Inattentional blindness | Attention selects task-relevant information; visibility alone is not selection. |
| Why massed cramming fades quickly | Missing spacing and reactivation intervals | Consolidation benefits depend on retrieval timing, not total exposure alone. |
| Why eyewitnesses confidently err | Reconstructive memory plus misinformation effect | Confidence is not accuracy; post-event information can alter the trace. |
| Why working memory feels so small | 3-4 chunks without rehearsal | Chunking borrows structure from long-term memory; it is not free capacity. |
| Why H.M. could not form new episodic memories | Hippocampal encoding role | Procedural and some semantic abilities can remain intact, so "memory" is not one system. |
| Why testing beats rereading | Retrieval practice | Retrieval strengthens access paths; rereading often produces familiarity without recall. |

---

## Common Confusion Points

**Working memory ≠ short-term memory**: STM (Atkinson-Shiffrin) is a storage buffer. WM (Baddeley) is an active manipulation workspace with multiple sub-systems. The central executive does *attention and control*, not just storage.

**Declarative ≠ explicit ≠ conscious**: Declarative memory has *two* sub-types: episodic and semantic. You can have intact semantic memory with destroyed episodic memory. "Explicit" = can verbally report; nondeclarative = can't. These distinctions matter clinically.

**Forgetting ≠ loss**: Information may still be *there* but inaccessible (retrieval failure). This explains why recognition is easier than recall — more retrieval cues. The information is often not *gone*, just not accessible via the current retrieval route.

**Levels of processing ≠ stages of processing**: "Levels" means depth of semantic analysis, not the number of processing stages. Shallow processing can be multi-stage; a single deep encoding beats multiple shallow ones.

**False memories ≠ lying**: False memories feel real and confident. Loftus's subjects genuinely believed the false mall experience. This is not confabulation from brain damage — it is a property of *normal* reconstructive memory. Confidence ≠ accuracy.

**Cross-reference**: For the neural mechanisms of hippocampal memory consolidation, theta oscillations, and place cells, see `neuroscience/02-SYSTEMS-CIRCUITS.md`. For the applied implications for learning, see `cognitive-science/09-APPLIED-BRIDGE.md`.


## Further reading in MAXIM

- [Spatial Cognition and Mental Rotation](10-SPATIAL-COGNITION-MENTAL-ROTATION.md)

- [Prospective Memory and Interrupted Intentions](11-PROSPECTIVE-MEMORY-INTERRUPTIONS.md)

- [Autobiographical Memory Across the Lifespan](12-AUTOBIOGRAPHICAL-MEMORY-LIFESPAN.md)

[Sleep and Memory Consolidation](18-SLEEP-MEMORY-CONSOLIDATION.md) examines how researchers compare retention after sleep and wakefulness.

See also [Cognitive load](COGNITIVE-LOAD.md).

See also [Selective attention](SELECTIVE-ATTENTION.md).

See also [Sustained attention](SUSTAINED-ATTENTION.md).

## Reports from the edge of sleep

- [A reply borrowed from the waking room](../psychology/A-REPLY-BORROWED-FROM-THE-WAKING-ROOM.md) · How could words spoken to one person become an answer to somebody else in a dream?
