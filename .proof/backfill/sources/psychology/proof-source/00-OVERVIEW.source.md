---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/psychology/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/psychology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:psychology:overview
kind: guide
module: psychology
section: psychology
title: Psychology - Overview
status: source-custody
source_custody: partial
current_path: psychology/00-OVERVIEW.md
canonical_path: psychology/00-OVERVIEW.md
backsource_ids: [proof-backfill:psychology:00-overview, git-history:psychology:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Psychology — Overview

To decide what a score can support and how much precision a comparison needs, see [Psychological Measurement](07-PSYCHOLOGICAL-MEASUREMENT.md).

Continue with [Lifespan Development](08-LIFESPAN-DEVELOPMENT.md) for its worked comparison.

Continue with [Motivation and Emotion](09-MOTIVATION-AND-EMOTION.md) for a worked comparison.

Continue with [Learning Across Settings](10-LEARNING-ACROSS-SETTINGS.md) for a worked example.

## Systems Architecture

Psychology includes distinct research traditions that study neural processes, cognition, development, and social behavior [@psych-os-contemporary].

```
PSYCHOLOGY AS A MEASUREMENT PROBLEM — FOUR ANALYSIS LEVELS
============================================================

              BIOLOGICAL                          SOCIAL
         (hardware / wetware)                (context / environment)
  ┌──────────────────────────┐      ┌──────────────────────────┐
  │ Neurotransmitters        │      │ Group norms              │
  │ HPA axis / cortisol      │◄────►│ Cultural scripts         │
  │ Neural circuits          │      │ Power structures         │
  │ Genetic variance (h²)    │      │ Conformity pressure      │
  │ Psychopharmacology       │      │ Role expectations        │
  └────────────┬─────────────┘      └─────────────┬────────────┘
               │                                   │
               │   ┌───────────────────────┐       │
               │   │      COGNITIVE        │       │
               ├──►│  (computation layer)  │◄──────┤
               │   │                       │       │
               │   │ Perception · Memory   │       │
               │   │ Attention · Language  │       │
               │   │ Decision / Judgment   │       │
               │   │ Executive control     │       │
               │   └───────────┬───────────┘       │
               │               │                   │
               │   ┌───────────▼───────────┐       │
               └──►│   CLINICAL / APPLIED  │◄──────┘
                   │   (cross-cutting)     │       │
                   │                       │       │
                   │ Diagnosis · Treatment │       │
                   │ I-O · Forensic        │       │
                   │ Health · Counseling   │       │
                   └───────────────────────┘       │

  ALL ARROWS ARE BIDIRECTIONAL:
   Bio → Cog:  serotonin levels alter decision thresholds
   Cog → Bio:  CBT measurably changes amygdala reactivity (fMRI)
   Social → Cog: conformity pressure shifts risk perception
   Cog → Social: attribution errors create self-fulfilling group dynamics
   Bio → Social: oxytocin modulates in-group trust
   Social → Bio: chronic social stress → cortisol dysregulation

  FUNDAMENTAL MEASUREMENT CONSTRAINTS:
   • Most constructs (personality, intelligence, motivation) are LATENT —
     never observed directly, only inferred from indicators
   • Self-report is the dominant instrument; demand characteristics are endemic
   • Effect sizes are small (median d ≈ 0.4); large samples required for power
   • Ecological validity gap: lab ≠ field; WEIRD samples ≠ humanity
```

### Field Map — Quick Reference

| Subdiscipline | Core Question | Key Method | Replication Status |
|---|---|---|---|
| Behavioral neuroscience | How does brain structure → behavior? | fMRI, lesion studies, animal models | Generally robust; imaging reproducibility improving |
| Cognitive psychology | How do perception, memory, attention work? | RT paradigms, signal detection, eye-tracking | Strong — conditioning, priming (basic), memory effects hold |
| Social psychology | How does social context shape behavior? | Lab experiments, surveys, field studies | Mixed — conformity/obedience hold; social priming collapsed |
| Personality | What are stable individual differences? | Psychometrics, longitudinal, twin studies | Strong — Big Five structure, heritability, predictive validity |
| Developmental | How do cognition/behavior change across lifespan? | Longitudinal, cross-sectional, habituation | Moderate — attachment basics hold; stage models oversimplified |
| Clinical | Which disorders exist and which treatments work? | RCTs, meta-analysis, diagnostic reliability | CBT effects robust; diagnostic boundaries contested (DSM revision cycle) |
| I-O psychology | What predicts job performance? | Meta-analysis, structured assessment, field RCTs | Strong — GMA validity (r≈.51), structured interviews (r≈.58) |
| Evolutionary | What is the adaptive function of behavior? | Cross-cultural comparison, modelling | Contested — framework generative but many specific claims untestable |
| Health psychology | How do behavior and health interact? | Longitudinal cohort, intervention RCTs | Moderate — stress-health link robust; specific mechanisms debated |

---

## The Big Picture

Psychology is the scientific study of behavior and mental processes. It occupies
awkward terrain between biology and social science, using methods borrowed from both.
The replication crisis exposed how much of the field's apparent consensus was methodological
artifact. What survived is still substantial — and important to know precisely because
of what didn't.

```
+----------------------------------------------------------------------+
|                    PSYCHOLOGY FIELD MAP (LAYERED)                    |
|                                                                      |
|  BIOLOGICAL ◄─────────────────────────────────────────► SOCIAL       |
|                                                                      |
|  Behav. neuroscience ─────────────────────────── Social psychology   |
|  Neuropsychology ──────────────────────────────── Cross-cultural     |
|  Psychopharmacology ───────────────────────────── Organizational     |
|  Evolutionary psych ───────────────────────────── Political psych    |
|  Behavioral genetics ──────────────────────────── Sociology (border) |
|                            │                                         |
|                    COGNITIVE LAYER (center)                          |
|                    Perception · Memory · Attention                   |
|                    Decision-making · Language                        |
|                    (overlaps cognitive-science/)                     |
|                            │                                         |
|  ┌─────────────────────────┴────────────────────────────────────┐    |
|  │          CLINICAL / APPLIED (cross-cutting layer)            │    |
|  │  Clinical · Counseling · Health · I-O · Forensic             │    |
|  │  These apply models from all three layers above              │    |
|  └──────────────────────────────────────────────────────────────┘    |
+----------------------------------------------------------------------+
```

---

## Section 1: The Replication Crisis

The most important context for evaluating psychological findings:

```
  OPEN SCIENCE COLLABORATION (2015):
  Reproduced 100 original psychology studies
  - 97% of originals found significant results (p < 0.05)
  - Only 36% of replications found significant results
  - Mean effect size in replications: ~50% of original

  WHAT COLLAPSED:
  ┌────────────────────────────────────────────────────────────────┐
  │ Social/behavioral priming (money primes greed, etc.)           │
  │ Ego depletion (using self-control depletes "muscle" of         │
  │ willpower) — major industry collapsed in meta-analysis         │
  │ Power posing (Amy Cuddy — testosterone/cortisol changes)       │
  │ Facial feedback hypothesis (pencil in mouth smiling study)     │
  │ "Macbeth effect" (moral cleansing through physical washing)    │
  │ Stereotype threat: effect size much smaller than original claim│
  └────────────────────────────────────────────────────────────────┘

  WHAT SURVIVED:
  ┌────────────────────────────────────────────────────────────────┐
  │ Big Five personality structure and validity                    │
  │ Cognitive dissonance effects (Festinger)                       │
  │ Classical and operant conditioning                             │
  │ Fear conditioning (amygdala) — robust across species           │
  │ Implicit memory and priming (basic, not social)                │
  │ Attachment theory (basic patterns)                             │
  │ Milgram-type obedience (Burger 2009 partial replication)       │
  │ CBT for depression and anxiety — effect sizes hold             │
  │ Intelligence/GMA prediction of outcomes                        │
  └────────────────────────────────────────────────────────────────┘
```

### Why It Happened

```
  STRUCTURAL CAUSES:
  ┌────────────────────────────────────────────────────────────────┐
  │ Publication bias: journals published positive results only     │
  │ → File drawer problem: failed replications unpublished         │
  │                                                                │
  │ Small samples: median psychology study N ~20-40                │
  │ → Underpowered → high false positive rate when replicated      │
  │                                                                │
  │ p-hacking / QRPs (Questionable Research Practices):            │
  │ Run analysis multiple ways; report only significant            │
  │ Add subjects until p < 0.05 (optional stopping)                │
  │ Hypothesize After Results Known (HARKing)                      │
  │                                                                │
  │ Analyst degrees of freedom: many plausible analysis choices;   │
  │ pick the one that works                                        │
  └────────────────────────────────────────────────────────────────┘

  REFORM MEASURES:
  Pre-registration (OSF, AsPredicted): hypotheses + analysis plan before data
  Registered Reports: peer review before data collection; publication guaranteed
  Open data + materials: replication enabled
  Multi-site replications (MANY Labs): different labs run same study
  Effect size emphasis over p-values
```

---

## Section 2: Effect Sizes in Context

```
  COHEN'S d REFERENCE:
  d = 0.2: small (difference between heights of 15/16-yr-old girls)
  d = 0.5: medium
  d = 0.8: large (IQ difference between college students/prison inmates)

  TYPICAL PSYCHOLOGY EFFECT SIZES:
  Social priming effects (mostly failed): ~d=0.3 claimed → ~0 replicated
  Stereotype threat: original d~0.7 → meta-analytic ~0.3–0.4
  CBT for depression: d~0.7–1.0 (one of the strongest effects)
  Big Five predicting job performance: r~0.2–0.5 depending on facet
  GMA predicting job performance: r~0.51 (robust)

  PRACTICAL SIGNIFICANCE ≠ STATISTICAL SIGNIFICANCE:
  With N=10,000, r=0.02 is statistically significant (p<0.05)
  But r=0.02 explains 0.04% of variance → practically trivial

  RULE OF THUMB: Before believing a psychology result:
  - Was it pre-registered?
  - Has it been independently replicated?
  - What is the effect size (not just significance)?
  - What is the sample (WEIRD?)
```

---

## Section 3: Historical Lineage

```
  PSYCHOLOGY HISTORY:
  ┌────────────────────────────────────────────────────────────────┐
  │ 1879 Leipzig: Wundt's first psychology lab                     │
  │ Structuralism (Wundt/Titchener): introspection to map mental   │
  │ elements; limited scientific traction                          │
  │                                                                │
  │ 1900s: Functionalism (James): what does mind DO? → adaptive    │
  │ Psychoanalysis (Freud): unconscious drives; clinical influence │
  │                                                                │
  │ 1920-1960: BEHAVIORISM (Watson/Skinner)                        │
  │ "Psychology should be a science of behavior, not mind"         │
  │ S-R (stimulus-response) associations; conditioning             │
  │ Mind as black box; reject introspection                        │
  │                                                                │
  │ 1956: COGNITIVE REVOLUTION                                     │
  │ Miller (7±2), Chomsky critique of Skinner, Simon/Newell AI     │
  │ Information processing models; mental representations OK again │
  │                                                                │
  │ 1980s+: Social-cognitive, evolutionary, neuro integration      │
  │ Gene-environment interaction research                          │
  │                                                                │
  │ 2010s+: Replication crisis → reform → more rigorous science    │
  └────────────────────────────────────────────────────────────────┘
```

---

## Section 4: Key Methodological Tensions

### WEIRD Problem

```
  HENRICH/HEINE/NORENZAYAN (2010): "The Weirdest People in the World?"

  96% of psychology studies use Western/Educated/Industrialized/Rich/Democratic
  samples, yet claim universal human nature

  DOCUMENTED VARIATION:
  Visual perception: Müller-Lyer illusion — Western populations see it;
                    Zulus and Namibians much less susceptible
  Fairness norms: Ultimatum game — Western students reject "unfair" offers;
                  some societies accept ANY positive offer (rational)
  Moral psychology: harm/care vs purity/authority vary dramatically
  Conformity: Asch experiments replicate less in individualistic cultures
  Perception: figure vs ground emphasis (Norenzayan/Masuda — East vs West)

  IMPLICATION: Treat many "universal" psychological findings with caution;
  replication in diverse populations essential
```

### Nature vs Nurture

```
  FALSE DICHOTOMY:
  Every behavioral trait is BOTH genetic AND environmental
  Heritability (h²) = proportion of variance due to genetic differences
  h² is NOT a fixed property of a trait — it depends on the range
  of environments in the sample

  Gene × Environment (G×E) interaction:
  Some genes expressed only in certain environments
  MAOA ("warrior gene") + childhood abuse → aggression (replicated weakly)
  Serotonin transporter (5-HTTLPR) + stress → depression — failed to replicate

  BEHAVIORAL GENETICS LESSONS:
  - Almost every trait is substantially heritable (~30-70%)
  - Shared environment (growing up in same home) matters surprisingly little
    for personality, IQ, many outcomes in adulthood
  - Non-shared environment (experiences that differ between siblings) matters more
  - Many specific candidate genes (GWAS) have tiny effects
```

---

## Module Map

| Module | Topic | Key Concepts |
|--------|-------|-------------|
| `01-SOCIAL-PSYCHOLOGY` | Conformity, obedience, attribution, attitude | Asch, Milgram, FAE, dissonance, SIT |
| `02-PERSONALITY` | Big Five, heritability, Dark Triad | OCEAN, NEO-PI-R, stability, MBTI critique |
| `03-CLINICAL` | Disorders and treatments | DSM-5, CBT/DBT/ACT, effect sizes, psychopharmacology |
| `04-ORGANIZATIONAL` | I-O psychology, selection, performance | GMA validity, structured interviews, JD-R, burnout |
| `05-PERSUASION-INFLUENCE` | Cialdini, ELM, disinformation | 6 principles + mechanism, prebunking, nudge theory |
| `06-HEALTH-STRESS` | HPA axis, allostatic load, well-being | Cortisol, ACEs, resilience, PERMA, mindfulness |

---

**Formal bridge:** Psychology's experimental methodology is identical to the
software engineering empiricism you already use. Hypothesis testing is A/B testing.
Statistical controls are the equivalent of holding variables constant in a system
experiment. Effect sizes map to practical significance metrics — the difference
between "this feature lifted conversion by 0.001%" (statistically significant in a
large log) and "this feature lifted conversion by 15%." Pre-registration maps to
committing to a success criterion before running the experiment, which any rigorous
A/B test framework requires. The replication crisis is the field's version of
discovering that most internal benchmarks don't hold up under production load: the
measurement instrument (p-hacking in lab conditions with N=30 undergrads) was optimized
for generating publishable results, not for producing generalizable knowledge. The
reforms — pre-registration, open data, multi-site replication, effect sizes over p-values
— are the same principles as rigorous experiment design in systems engineering.

## Decision Cheat Sheet

**Evaluating a psychology claim — checklist:**

| Gate | Check | Fail condition |
|------|-------|----------------|
| Pre-registration | Was the hypothesis registered before data collection? | Post-hoc hypotheses may be HARKing |
| Independent replication | Has it replicated in at least 2 independent labs? | Single-study findings are provisional |
| Effect size | Is d or r large enough to matter for your application? | d < 0.2 or r < 0.1 rarely matters practically |
| Sample | WEIRD? College undergrads? US only? | Generalization to other populations is unclear |
| Lab vs field | Does it replicate outside controlled conditions? | Lab effects often shrink in field settings |

**What to use when:**

| Question | Evidence-Based Answer |
|---|---|
| Which psychological findings are reliable? | Big Five, conditioning, cognitive phenomena, clinical CBT effects |
| Which famous findings failed replication? | Ego depletion, power posing, social priming, some stereotype threat magnitudes |
| Best predictor of job performance? | GMA (general mental ability) r~0.51; structured interviews r~0.58 |
| Does personality predict outcomes? | Yes — Conscientiousness predicts job performance, longevity; Neuroticism predicts mental health |
| Do MBTI types predict anything? | No — poor reliability and validity; not used by personality researchers |
| Is mindfulness evidence-based? | Moderate effects on anxiety/depression/pain; hype exceeds evidence for many claims |
| Best treatment for depression? | CBT (d~0.7-1.0); medication (similar); combined superior for severe; CBT-I for sleep-related |

---

## Common Confusion Points

**Replication crisis ≠ psychology is fake**: it means specific claims were overstated and
methodology was insufficient. The methodological problems have been widely identified and
reforms are underway. Robust findings remain robust.

**Heritability ≠ genetic determinism**: h² = 60% for IQ doesn't mean 60% of your
intelligence is fixed by genes. It means 60% of the VARIANCE in IQ in a given population
in a given environment is explained by genetic variance. In a world with no environmental
variation (everyone had identical environments), h² would approach 100% even though
environment still matters enormously.

**Effect size context**: psychology studies routinely report "significant" results that
explain 1-4% of variance. These might be statistically real but practically trivial.
The question is always: is this large enough to matter for any real application?

**p < 0.05 is not "the result is true"**: the p-value is the probability of observing
data this extreme IF the null hypothesis were true. It says nothing directly about the
probability that the hypothesis is true. With multiple comparisons, publication bias,
and p-hacking, the false discovery rate in the literature was estimated at >50% before
reform efforts.

See also [Eyewitness Memory](11-EYEWITNESS-MEMORY.md).

See also [Psychology of Time Perception](12-TIME-PERCEPTION.md).

See also [Psychology of Language Processing](13-PSYCHOLOGY-LANGUAGE-PROCESSING.md).

See also [Psychology of Skill Expertise](14-PSYCHOLOGY-OF-SKILL-EXPERTISE.md).

See also [Psychology of Category Learning](15-PSYCHOLOGY-OF-CATEGORY-LEARNING.md).

See also [Attachment Assessment across Childhood](33-CHILDHOOD-ATTACHMENT-ASSESSMENT.md).

See also [Effort Discounting in Decision-Making](34-EFFORT-DISCOUNTING.md).

See also [Bystander Intervention and Ambiguity](35-BYSTANDER-INTERVENTION-AMBIGUITY.md).

See also [Ecological Momentary Assessment in Psychology](36-ECOLOGICAL-MOMENTARY-ASSESSMENT.md).

See also [Joint Attention in Early Development](37-JOINT-ATTENTION.md).

See also [Appraisal Theories of Emotion](38-APPRAISAL-THEORIES-EMOTION.md).

See also [Stereotype Threat and Experimental Design](39-STEREOTYPE-THREAT-DESIGN.md).

See also [Within-Person Designs in Psychology](40-WITHIN-PERSON-DESIGNS.md).

See also [Executive Function in Preschool](41-PRESCHOOL-EXECUTIVE-FUNCTION.md).

See also [Identity Development in Adolescence](42-ADOLESCENT-IDENTITY-DEVELOPMENT.md).

See also [Serial Position in Free Recall](43-SERIAL-POSITION-FREE-RECALL.md).

See also [Age and Temporal Order Memory](47-AGE-AND-TEMPORAL-ORDER-MEMORY.md).

See also [Cue Overload in Retrieval](48-CUE-OVERLOAD-IN-RETRIEVAL.md).

See also [Social Buffering of Stress](49-SOCIAL-BUFFERING-OF-STRESS.md).

See also [Attrition in Developmental Cohorts](50-ATTRITION-IN-DEVELOPMENTAL-COHORTS.md).

See also [Infant Visual Habituation Experiments](INFANT-VISUAL-HABITUATION.md).

See also [Tip-of-the-Tongue States](TIP-OF-THE-TONGUE-STATES.md).

See also [Attentional Blink Experiments](ATTENTIONAL-BLINK-EXPERIMENTS.md).

See also [Learned Helplessness and Controllability](LEARNED-HELPLESSNESS-AND-CONTROLLABILITY.md).

See also [Scale Invariance in Interval Timing](SCALE-INVARIANCE-IN-INTERVAL-TIMING.md).

See also [Object Permanence Task Design](OBJECT-PERMANENCE-TASK-DESIGN.md).

See also [Temperament](55-TEMPERAMENT.md).

See also [Personality traits across situations](53-PERSONALITY-TRAITS-ACROSS-SITUATIONS.md).

See also [Domains and facets in Big Five measurement](51-DOMAINS-AND-FACETS-IN-BIG-FIVE-MEASUREMENT.md).

See also [Self-concept](54-SELF-CONCEPT.md).

See also [Self-esteem](57-SELF-ESTEEM.md).

See also [Episodic memory](58-EPISODIC-MEMORY.md).

See also [Attachment theory](59-ATTACHMENT-THEORY.md).

See also [Procedural memory](60-PROCEDURAL-MEMORY.md).

See also [Adolescent development](61-ADOLESCENT-DEVELOPMENT.md).

See also [Priming](62-PRIMING.md).

See also [Cognitive development in childhood](63-COGNITIVE-DEVELOPMENT-IN-CHILDHOOD.md).

See also [Forgetting](64-FORGETTING.md).

See also [Temperament and goodness of fit](65-TEMPERAMENT-AND-GOODNESS-OF-FIT.md).

See also [Reward schedules](66-REWARD-SCHEDULES.md).

See also [Piaget’s conservation tasks](67-PIAGETS-CONSERVATION-TASKS.md).

See also [Ebbinghaus’s savings method](68-EBBINGHAUS-SAVINGS-METHOD.md).

See also [Transfer of learning](TRANSFER-OF-LEARNING.md).

See also [Adult development](ADULT-DEVELOPMENT.md).

See also [Psychological resilience](PSYCHOLOGICAL-RESILIENCE.md).

See also [Habituation](HABITUATION.md).

See also [Emotion regulation](EMOTION-REGULATION.md).

See also [Peer rejection](PEER-REJECTION.md).

See also [Generalization and discrimination learning](GENERALIZATION-AND-DISCRIMINATION-LEARNING.md).

See also [The Stroop color–word task](STROOP-COLOR-WORD-TASK.md).

See also [Emotion recognition](EMOTION-RECOGNITION.md).

See also [Psychological experiments](PSYCHOLOGICAL-EXPERIMENTS.md).

## Related studies of attention and memory

- [Working memory models](WORKING-MEMORY-MODELS.md)
- [The vigilance decrement in sustained attention](THE-VIGILANCE-DECREMENT-IN-SUSTAINED-ATTENTION.md)
- [Signal detection in psychological experiments](SIGNAL-DETECTION-IN-PSYCHOLOGICAL-EXPERIMENTS.md)

## Related studies in social psychology

- [Habit discontinuity after a change of setting](HABIT-DISCONTINUITY-AFTER-A-CHANGE-OF-SETTING.md)
