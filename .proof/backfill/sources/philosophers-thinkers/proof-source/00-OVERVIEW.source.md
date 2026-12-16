---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/philosophers-thinkers/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/philosophers-thinkers/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:philosophers-thinkers:overview
kind: guide
module: philosophers-thinkers
section: philosophers-thinkers
title: Philosophers and Thinkers - Overview
status: source-custody
source_custody: partial
current_path: philosophers-thinkers/00-OVERVIEW.md
canonical_path: philosophers-thinkers/00-OVERVIEW.md
backsource_ids: [proof-backfill:philosophers-thinkers:00-overview, git-history:philosophers-thinkers:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Philosophers & Thinkers — Overview

## The Big Picture

Labels such as rationalist and empiricist can describe a philosopher's approach in one area of inquiry without capturing their methods in another [@philosophers-thinkers-source-00].

Philosophy is not one discipline — it is several that share a method: rigorous argument about fundamental questions. The fields split roughly into:

```
PHILOSOPHY
├── METAPHYSICS ─── what exists? (ontology, substance, causation, time)
├── EPISTEMOLOGY ── how do we know? (justification, skepticism, truth)
├── LOGIC ──────── what follows from what? (validity, inference, formal systems)
├── ETHICS ─────── what should we do? (normative theory, meta-ethics)
├── POLITICAL ───── how should societies be organized?
├── PHILOSOPHY OF MIND ── what is consciousness? (qualia, intentionality)
├── PHILOSOPHY OF LANGUAGE ── how does language mean? (reference, truth)
└── PHILOSOPHY OF SCIENCE ── what makes knowledge scientific?
```

Every major philosopher touches several simultaneously. The history of philosophy is not a list of answers — it is a conversation where each generation responds to the previous generation's problems.

---

## Chronological Map

```
ANCIENT (600 BCE – 300 CE)
  Pre-Socratics ─────── Plato ──────── Aristotle ──────── Hellenistic Schools
  (Thales, Heraclitus,  (Forms,         (Logic, science,   (Epicureans, Stoics,
   Parmenides, Zeno)     Republic)       Politics)          Skeptics, Cynics)
         |
         v (transmission via Islamic and Byzantine scholars)

MEDIEVAL (300 – 1400 CE)
  Augustine (354–430) ─── Avicenna (980–1037) ─── Aquinas (1225–1274)
  Neo-Platonic                   Islamic                Scholastic synthesis
  Christian theology             rationalism            (Aristotle + Christianity)

EARLY MODERN (1600 – 1750)
  RATIONALISTS                           EMPIRICISTS
  Descartes → Spinoza → Leibniz          Locke → Berkeley → Hume
  (reason = secure foundation)           (experience = only foundation)
         |                                       |
         └───────────────────┬──────────────────┘
                             v

CRITICAL / IDEALIST (1750 – 1850)
  Kant ────── Fichte ────── Schelling ────── Hegel
  (synthesizes  (absolute      (Naturphil.)     (Geist, dialectic,
   rat. + emp.)  subject)                        historical reason)

19TH CENTURY REACTIONS (1820 – 1900)
  Schopenhauer ─── Marx ─── Kierkegaard ─── Nietzsche
  (Will)            (matter)  (existence)     (revaluation of values)

20TH CENTURY
  ANALYTIC TRADITION               CONTINENTAL TRADITION
  Frege → Russell →                Husserl → Heidegger →
  Wittgenstein (TLP) →             Sartre / Camus →
  Vienna Circle →                  Merleau-Ponty →
  Quine → Davidson                 Rawls, Habermas
```

---

## Why This Matters to Someone with MIT TCS Background

Philosophy and theoretical computer science share more machinery than most people recognize:

| CS Concept | Philosophical Origin |
|------------|---------------------|
| Formal logic / proof systems | Frege's Begriffsschrift (1879) — first predicate logic |
| Type theory | Russell's ramified theory of types (response to his own paradox) |
| The halting problem / undecidability | Hilbert's Entscheidungsproblem — the question Church/Turing answered |
| Lambda calculus | Church — grew directly from philosophical logic tradition |
| Modal logic / possible worlds | Kripke — now standard in program verification, epistemic logic |
| Formal semantics | Frege's sense/reference → Tarski's truth theory → model theory |
| Gödel incompleteness | Response to Russell/Hilbert's logicist program |
| Computability as epistemology | Turing's machines as models of effective procedure |
| Hard problem of consciousness | Chalmers — directly engaged in AI consciousness debates |

The analytic tradition (File 08) is the most directly relevant. Frege invented quantifier logic; Russell tried to reduce mathematics to logic (the project that birthed type theory); Wittgenstein's Tractatus is a formal theory of representation; Quine's critique of analyticity echoes debates about specification and semantics.

---

## Directory Structure

```
File 01 — Ancient Greek     The foundation. Every subsequent debate traces back here.
File 02 — Hellenistic/Roman Ethics and cosmopolitanism as practical philosophy.
File 03 — Medieval/Islamic  How Greek philosophy survived, transformed, and returned.
File 04 — Rationalists      The "deduce everything from clear ideas" project.
File 05 — Empiricists       The "experience is all we have" counter-project.
File 06 — Kant/Idealism     The synthesis that defines modern philosophy's structure.
File 07 — 19th Century      Reaction against Hegel — existentialism, materialism.
File 08 — Analytic          Logic-driven philosophy (closest to TCS background).
File 09 — Continental       Phenomenology, existentialism, political philosophy.
```

---

## Key Terms Reference

| Term | What It Means | Who It's Central To |
|------|--------------|---------------------|
| **A priori / a posteriori** | Known independent of / dependent on experience | Kant |
| **Analytic / synthetic** | True by meaning alone / true by fact about world | Kant; contested by Quine |
| **Substance** | What exists independently; substrate of properties | Aristotle, Descartes, Spinoza |
| **Form (eidos)** | Abstract essence; what makes a thing what it is | Plato, Aristotle |
| **Dialectic** | Reasoning through contradiction to higher synthesis | Plato (dialogue), Hegel |
| **Categorical imperative** | Act only on maxims you could will to be universal law | Kant |
| **Will to power** | Not domination but self-overcoming, creative drive | Nietzsche |
| **Intentionality** | Consciousness is always directed at / about something | Husserl, Brentano |
| **Being-in-the-world** | Existence is embedded, not a detached observation | Heidegger |
| **Language games** | Meaning is use in a practice, not reference to objects | Wittgenstein (PI) |
| **Veil of ignorance** | Design justice principles without knowing your social position | Rawls |
| **Sense / reference** | Two aspects of meaning: descriptive content vs. what is named | Frege |

---

## Who to Cite for What

| You need the thinker who... | Cite |
|-----------------------------|------|
| Invented formal predicate logic | Frege (Begriffsschrift, 1879) |
| Reduced mathematics to logic | Russell & Whitehead (Principia Mathematica) |
| Showed that reduction has limits | Gödel (incompleteness theorems) |
| Analyzed knowledge and justified belief | Plato (Theaetetus), then Gettier (1963) |
| Argued for mind-body dualism | Descartes (Meditations) |
| Argued against dualism (one substance) | Spinoza (Ethics) |
| Explained how language refers | Frege (sense/reference), Kripke (rigid designators) |
| Made ethics unconditionally rational | Kant (Groundwork) |
| Made ethics consequentialist | Bentham, Mill |
| Connected virtue to human flourishing | Aristotle (Nicomachean Ethics) |
| Showed limits of pure reason | Hume (induction problem), Kant (antinomies) |
| Argued history has a rational structure | Hegel (Phenomenology of Spirit) |
| Stood Hegel on his head | Marx (materialist dialectic) |
| Analyzed justice and fairness | Rawls (A Theory of Justice) |
| Examined structure of consciousness | Husserl (Logical Investigations) |
| Asked what it means to exist | Heidegger (Being and Time), Sartre (Being and Nothingness) |

---

## Common Confusion Points

**"Philosophy is just opinions"** — Philosophy makes arguments: premises, valid inferences, conclusions. Bad philosophy is bad argument; good philosophy is rigorous argument about questions that resist empirical resolution.

**Rationalism vs. Empiricism** — The standard framing (reason alone vs. experience alone) is too clean. Descartes did controlled experiments; Hume used careful reasoning. The split is really about what provides certainty: innate rational intuitions or sensory experience?

**Plato vs. Aristotle as permanent polarity** — Raphael's "School of Athens" (Plato pointing up, Aristotle gesturing down) is a useful shorthand but misleads. Aristotle studied with Plato for twenty years; his logic and metaphysics are deeply shaped by Platonic problems. The split is in method and emphasis, not opposition.

**"Kant is impossible"** — The first Critique has a clear architecture: transcendental aesthetic (space/time as forms of intuition) → transcendental analytic (categories of understanding) → transcendental dialectic (where reason overreaches into antinomies). The difficulty is terminological. The argument is: we bring structure to experience; experience doesn't just print itself on a passive mind.

**Hegel vs. Marx** — Marx's historical materialism explicitly inverts Hegel: Hegel said history is the development of Geist (Mind/Spirit through contradiction); Marx said it's the development of material productive forces and class conflict. Marx called this "standing Hegel on his head."

**Wittgenstein early vs. late** — TLP (1921) and PI (1953) are near-opposite positions. TLP: language pictures the world via logical form; the limits of language are the limits of the world; what can't be said must be passed over in silence. PI: meaning is use in practices (language games); there is no single underlying logical form; philosophy's job is therapeutic, not constructive. Wittgenstein publicly repudiated TLP.

**Analytic vs. Continental split** — This is a 20th-century institutional division, not a deep philosophical divide. Wittgenstein is claimed by both traditions. Rawls is analytic in method but engages deeply with political theory that has continental roots. The split tracks academic culture (journals, hiring, methods) more than philosophical substance.
