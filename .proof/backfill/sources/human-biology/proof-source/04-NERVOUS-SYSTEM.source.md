---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 04-NERVOUS-SYSTEM.md or promote .proof/backfill/sources/human-biology/proof-source/04-NERVOUS-SYSTEM.source.md after review"
proof_original: "04-NERVOUS-SYSTEM.md"
proof_repair_command: "proof backfill 04-NERVOUS-SYSTEM.md --output-source .proof/backfill/sources/human-biology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:human-biology:nervous-system
kind: guide
module: human-biology
section: human-biology
title: Nervous System
status: source-custody
source_custody: partial
current_path: human-biology/04-NERVOUS-SYSTEM.md
canonical_path: human-biology/04-NERVOUS-SYSTEM.md
backsource_ids: [proof-backfill:human-biology:04-nervous-system, git-history:human-biology:04-nervous-system]
concepts: [nervous, system]
root_concepts: [nervous, system]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Nervous System

## The Big Picture

Neurons transmit signals, while glial cells support nervous tissue through functions such as regulating the local environment and forming myelin [@openstax-ap-12-2-nervous-tissue].

```
NERVOUS SYSTEM
┌────────────────────────────────────────────────────────────────┐
│  CENTRAL (CNS)                   PERIPHERAL (PNS)              │
│  brain + spinal cord             everything else               │
│  ┌──────────────┐               ┌────────────────────────┐     │
│  │ BRAIN        │               │  SOMATIC               │    │
│  │ cerebrum     │               │  voluntary motor +     │    │
│  │ cerebellum   │               │  sensory to/from skin, │    │
│  │ brainstem    │               │  muscle, joints        │    │
│  └──────────────┘               ├────────────────────────┤    │
│  ┌──────────────┐               │  AUTONOMIC (ANS)        │    │
│  │ SPINAL CORD  │               │  involuntary visceral  │    │
│  │ 31 segments  │               │  Sympathetic (T1-L2)   │    │
│  │ sensory in / │               │  Parasympathetic       │    │
│  │ motor out    │               │  (CN III/VII/IX/X, S2-4│    │
│  └──────────────┘               │  Enteric (GI wall)     │    │
│                                 └────────────────────────┘    │
└────────────────────────────────────────────────────────────────┘
```

CNS = protected (skull + vertebrae + meninges + BBB + CSF)
PNS = no BBB, directly accessible, some regeneration possible

---

## Brain Regions

```
CEREBRAL CORTEX (4 lobes per hemisphere)
┌─────────────────────────────────────────────────────────────┐
│  FRONTAL           │  PARIETAL                              │
│  Primary motor     │  Primary somatosensory (postcentral)   │
│  (precentral gyrus)│  Spatial processing                    │
│  Prefrontal:       │  Body image                            │
│  executive, working│                                        │
│  memory, inhibition│                                        │
├─────────────────────┤─────────────────────────────────────  │
│  TEMPORAL          │  OCCIPITAL                             │
│  Primary auditory  │  Primary visual (V1: striate cortex)   │
│  Wernicke's area   │  V2–V5: motion, color, object          │
│  (language compreh)│  recognition                           │
│  Hippocampus       │                                        │
│  (memory encoding) │                                        │
└─────────────────────────────────────────────────────────────┘

DEEP STRUCTURES:
  Basal ganglia (striatum, globus pallidus, substantia nigra, STN)
    → movement initiation and suppression, habit formation
  Thalamus: relay station — almost all sensory info passes through
    (except olfaction → goes direct to cortex)
  Hypothalamus: master homeostasis controller + circadian clock (SCN)
    + appetite (arcuate nucleus), temperature, osmoregulation
  Limbic system: emotion + memory
    Amygdala: threat detection, fear conditioning, emotional salience
    Hippocampus: spatial maps, episodic memory encoding
    Cingulate cortex: conflict monitoring, pain affect, social cognition

CEREBELLUM:
  Timing + coordination of movement, balance, motor learning
  Receives: sensory info (proprioception, vestibular) + motor commands
  Outputs: corrective signals to motor cortex (via thalamus)
  Damage → ataxia, dysmetria, intention tremor (opposite limb side NOT affected — ipsilateral)

BRAINSTEM (midbrain / pons / medulla):
  Houses cranial nerve nuclei III–XII
  Controls: respiration, cardiovascular, consciousness (reticular formation)
  Crossroads: all descending motor + ascending sensory tracts pass through
```

---

## Spinal Cord: Organization

```
CROSS-SECTION (cervical level):
          Dorsal horn (sensory)
               ↑↑↑
    ┌──────────────────────────┐
    │   Gray matter (H shape)  │
    │   Dorsal horn: sensory   │
    │   processing, relay      │
    │   Ventral horn: motor    │
    │   neuron cell bodies     │
    │   Lateral horn: ANS      │
    │   (thoracic/lumbar)      │
    └──────────────────────────┘
               ↓↓↓
          Ventral horn (motor)

WHITE MATTER (myelinated tracts surrounding gray):
  Dorsal columns (posterior):
    Ipsilateral fine touch, vibration, proprioception
    → ascends ipsilateral → decussates in medulla → thalamus → cortex

  Spinothalamic tracts (anterolateral):
    Pain, temperature, crude touch
    → synapse in dorsal horn → IMMEDIATELY decussate → ascend contralateral
    → thalamus → cortex (S1)

  Corticospinal tract (lateral white matter, descending):
    Voluntary motor
    → decussates in medulla (pyramidal decussation)
    → descends contralateral → synapses on ventral horn motor neurons
```

### Spinal Cord Lesion Pattern Logic

```
Brown-Séquard (half cord):
  Ipsilateral: ↓ motor (corticospinal) + ↓ dorsal column sensation
  Contralateral: ↓ pain/temp (spinothalamic)

Complete cord transection:
  Below level: bilateral loss of all sensation + motor
  At level: LMN signs (flaccid, fasciculations)
  Below level: UMN signs (spastic, hyperreflexia) — after spinal shock resolves

Anterior cord syndrome (anterior spinal artery):
  ↓ Motor + pain/temp; preserved proprioception/vibration (dorsal columns spared)

Central cord syndrome (hyperextension in elderly):
  Arms > legs weakness (cervical somatotopic: arms center, legs periphery of cord)
```

---

## Upper vs Lower Motor Neuron Signs

```
UPPER MOTOR NEURON (UMN)           LOWER MOTOR NEURON (LMN)
(lesion in cortex or               (lesion in ventral horn,
 corticospinal tract)               peripheral nerve, or NMJ)

↑ Muscle tone (spasticity)         ↓ Muscle tone (flaccidity)
Hyperreflexia                      Hyporeflexia / areflexia
Babinski sign (upgoing toe)        No Babinski
No fasciculations                  Fasciculations (denervation)
No atrophy (initially)             Muscle atrophy (rapid)
Clasp-knife resistance             No clasp-knife

Examples:                          Examples:
  Stroke, MS, ALS (UMN component)   ALS (LMN component), polio,
  Spinal cord injury                GBS, Bell's palsy, disc herniation
```

---

## Cranial Nerves (CN I–XII)

| CN | Name | Type | Key function | Clinical test |
|----|------|------|--------------|---------------|
| I | Olfactory | Sensory | Smell | Identify odor each nostril |
| II | Optic | Sensory | Vision | Visual acuity, visual fields |
| III | Oculomotor | Motor | Eye movements (SR/IR/MR/IO), pupil constriction, lid elevation | Pupil light reflex, extraocular movements |
| IV | Trochlear | Motor | Superior oblique (down + inward) | Intorsion on downgaze |
| V | Trigeminal | Both | Facial sensation (3 divisions) + mastication | Corneal reflex (afferent V1), jaw clench |
| VI | Abducens | Motor | Lateral rectus (abduction) | Eye abduction |
| VII | Facial | Both | Facial expression, taste (ant. 2/3 tongue), lacrimation, salivation | Facial symmetry, raise eyebrows (UMN: lower face only) |
| VIII | Vestibulocochlear | Sensory | Hearing + balance | Tuning fork tests (Rinne/Weber), Dix-Hallpike |
| IX | Glossopharyngeal | Both | Taste (post. 1/3 tongue), parotid, carotid body, gag reflex (afferent) | Gag (IX afferent, X efferent) |
| X | Vagus | Both | Parasympathetic to thorax/abdomen, larynx, pharynx, taste | Voice hoarseness, gag (efferent) |
| XI | Accessory | Motor | SCM + trapezius | Shrug, head turn against resistance |
| XII | Hypoglossal | Motor | Tongue movement | Tongue protrusion (deviates toward weak side) |

---

## Autonomic Nervous System

### Sympathetic vs Parasympathetic

```
                 SYMPATHETIC           PARASYMPATHETIC
Origin           T1–L2 (spinal)        CN III, VII, IX, X; S2–4
First synapse    Paravertebral/         Ganglia near/in target organ
                 prevertebral ganglia   (long preganglionic, short post)
Preganglionic    Short                 Long
Postganglionic   Long                  Short
Transmitter at   ACh (nicotinic)       ACh (nicotinic)
ganglion
Transmitter at   NE (adrenergic)       ACh (muscarinic)
target
Exception        Adrenal medulla       —
                 (preganglionic →
                 epi/NE directly)
                 Sweat glands:
                 ACh (muscarinic)
```

### Adrenergic Receptor Pharmacology

| Receptor | Location | Effect | Drug examples |
|----------|----------|--------|---------------|
| α₁ | Vascular smooth muscle, iris | Vasoconstriction, pupil dilate | Phenylephrine |
| α₂ | Presynaptic, CNS | ↓ NE release (auto), ↓ sympathetic outflow | Clonidine |
| β₁ | Heart | ↑ HR, ↑ contractility | Dobutamine, metoprolol (blocker) |
| β₂ | Bronchi, vascular SM | Bronchodilate, vasodilate | Albuterol |
| β₃ | Adipose, bladder | Lipolysis, bladder relaxation | Mirabegron |
| M₁ | CNS, gastric | Learning, acid secretion | Pirenzepine (blocker) |
| M₂ | Heart | ↓ HR | Atropine (blocker) |
| M₃ | Glands, smooth muscle, endothelium | Secretion, contraction, NO (vasodilation) | Glycopyrrolate (blocker) |

---

## Neuron Electrophysiology

### Action Potential

```
MEMBRANE POTENTIAL (mV)
 +40 ─── threshold (~−55 mV) ─── peak (+40) ─── repolarization ─── hyperpolarization
  |                    ↑                 ↑                ↑                ↑
  |          Na⁺ channels open   Na⁺ inactivate  K⁺ channels open  K⁺ slowly close
  −70
  (resting)

ALL-OR-NOTHING: sub-threshold → no AP; at threshold → full AP
Refractory period: absolute (Na⁺ inactivated, impossible to fire) + relative (hyperpolarized)
```

### Synaptic Transmission

```
AP in presynaptic axon terminal
  ↓
Voltage-gated Ca²⁺ channels open
  ↓
Ca²⁺ influx → SNARE complex → vesicle fusion → neurotransmitter release
  ↓
NT diffuses across synaptic cleft (~20 nm)
  ↓
Binds postsynaptic receptors:
  Ionotropic (AMPA, NMDA, GABA-A, nAChR): direct channel opening → fast (ms)
  Metabotropic (mGluR, GABA-B, adrenergic, muscarinic): G protein → 2nd messenger → slower (sec-min)
  ↓
EPSP (excitatory) or IPSP (inhibitory)
  ↓
Spatial + temporal summation at axon hillock
  ↓
If threshold reached → AP fires in postsynaptic neuron
```

---

## Blood-Brain Barrier

```
BRAIN CAPILLARY:
  Endothelial cells: TIGHT JUNCTIONS (no fenestrae, minimal pinocytosis)
  Astrocytic end-feet: enwrap capillaries, maintain barrier, signaling
  Pericytes: regulate permeability, contractile

WHAT CROSSES:
  Freely: O₂, CO₂, lipid-soluble molecules (anesthetics, ethanol, many CNS drugs)
  By carrier: glucose (GLUT1), amino acids (LAT transporters), some ions
  NOT: large proteins, most polar molecules, many antibiotics (hence CNS infections hard to treat)
  Active efflux: P-glycoprotein (MDR1) pumps many drugs OUT — major drug resistance mechanism

CIRCUMVENTRICULAR ORGANS (no BBB — need blood sensing):
  Area postrema (vomiting trigger), subfornical organ, OVLT (osmolality)
  Posterior pituitary (ADH/oxytocin release into blood)
```

---

## CSF

```
Production: choroid plexus (lateral + 3rd + 4th ventricles)
Volume: ~150 mL; produced ~500 mL/day → complete turnover 3–4×/day
Circulation: lateral ventricles → 3rd ventricle → cerebral aqueduct → 4th ventricle
             → subarachnoid space (via foramina of Magendie + Luschka)
             → surrounds brain + spinal cord → absorbed at arachnoid granulations → venous sinuses

Normal CSF:
  Pressure: 7–18 cmH₂O (lumbar puncture opening pressure)
  Protein: 15–45 mg/dL (low — BBB keeps proteins out)
  Glucose: 50–80 mg/dL (~2/3 serum glucose)
  Cells: < 5 white cells/μL

Lumbar puncture: L3-L4 or L4-L5 space (below L1-2 where cord ends → no cord injury risk)
```

---

## Major Sensory Pathways

```
DORSAL COLUMN vs SPINOTHALAMIC — side-by-side with decussation

Modality:   Fine touch / vibration /       Pain / temperature /
            proprioception                 crude touch

            IPSILATERAL ASCENT             CONTRALATERAL ASCENT
            (decussates HIGH in medulla)   (decussates LOW at spinal level)

Cortex (S1) ← VPL thalamus             VPL thalamus → Cortex (S1)
                  ↑                           ↑
         Medial lemniscus              Anterolateral funiculus
          (after decussation)           (after decussation)
                  ↑                           ↑
    MEDULLA: nucleus gracilis/       SPINAL CORD dorsal horn:
             cuneatus → decussate    2° neuron decussates
                  ↑                  immediately at entry level
         Dorsal columns                     ↑
         (ipsilateral ascent)         Dorsal horn (1° synapse)
                  ↑                         ↑
           DRG (1° neuron)            DRG (1° neuron)
                  ↑                         ↑
           Peripheral nerve            Peripheral nerve
           (touch/vibration/prop)      (pain/temp/crude touch)

KEY CLINICAL LOGIC:
  Brown-Séquard (hemi-cord lesion at level X):
    IPSILATERAL below X: ↓ dorsal column (touch/vibration/proprioception)
                         ↓ motor (corticospinal already decussated above)
    CONTRALATERAL below X: ↓ pain/temp (spinothalamic decussated at X)
  → The two deficits are on opposite sides because decussation occurs at
    different levels for the two pathways

VISUAL PATHWAY (optic chiasm decussation):
  Nasal retinal fibers (temporal visual field) cross at chiasm
  Temporal retinal fibers (nasal visual field) stay ipsilateral
  → Each optic tract contains full contralateral hemifield from both eyes
  → Damage to optic tract/radiation → homonymous hemianopia
  → Chiasm damage (pituitary mass): bitemporal hemianopia (nasal fibers cut)
  Meyer's loop: inferior retina fibers loop through temporal lobe (anterior)
  → Temporal lobe lesion → contralateral superior quadrantanopia ("pie in sky")
```

---

## Neuropharmacology Reference

| Drug class | Mechanism | Examples | Use |
|------------|-----------|---------|-----|
| SSRIs | Block serotonin reuptake (SERT) | Fluoxetine, sertraline | Depression, anxiety, OCD |
| SNRIs | Block 5-HT + NE reuptake | Venlafaxine, duloxetine | Depression, neuropathic pain |
| TCAs | Block NE + 5-HT reuptake + anticholinergic | Amitriptyline | Depression, neuropathic pain |
| MAOIs | Block monoamine oxidase | Phenelzine | Atypical depression (tyramine interaction risk) |
| Benzodiazepines | Positive allosteric modulator GABA-A | Diazepam, lorazepam | Anxiety, seizures, anesthesia adjunct |
| Typical antipsychotics | D₂ receptor antagonist | Haloperidol, chlorpromazine | Schizophrenia (EPS side effects) |
| Atypical antipsychotics | D₂ + 5-HT₂A antagonism | Olanzapine, clozapine, aripiprazole | Schizophrenia, bipolar (metabolic side effects) |
| Levodopa + carbidopa | Dopamine precursor (carbidopa blocks peripheral decarboxylase) | Sinemet | Parkinson's disease |
| AChE inhibitors | Inhibit acetylcholinesterase → ↑ ACh | Donepezil, physostigmine, organophosphates | Alzheimer's, myasthenia gravis, glaucoma; tox with OP |
| Local anesthetics | Block voltage-gated Na⁺ channels | Lidocaine, bupivacaine | Regional anesthesia; blocked preferentially in active nerve |

---

## Engineering Bridges

**Action potential as digital signal on an analog wire**
The AP is all-or-nothing — a fixed-amplitude, fixed-duration pulse (~100 mV, ~1 ms). The signal is digital in that information is carried in the timing and frequency of spikes, not in spike amplitude. This is pulse-frequency modulation: rate codes map analog quantities (force, light intensity) to firing rates (0–200 Hz). Unlike digital signals in silicon, the AP is not clocked: events are asynchronous, and precise spike timing carries information in some systems (auditory brainstem: submillisecond interaural differences).

**Synapse as API call — ionotropic vs metabotropic**
Ionotropic receptors (AMPA, NMDA, GABA-A, nAChR) are ligand-gated channels: binding directly opens an ion channel, current flows in ~1 ms. This is a synchronous RPC — the effector response is immediate, tightly coupled, and fast. Metabotropic receptors (mGluR, GABA-B, muscarinic, adrenergic) activate G-proteins → second messengers → downstream kinases. This is an asynchronous message queue: decoupled, slower (100 ms–seconds), amplified (one ligand → many second messenger molecules), and capable of long-lasting effects (gene expression via CREB). Choosing between them is choosing between tight coupling and scalability.

**Blood-brain barrier as defense in depth**
The BBB is a layered security perimeter: endothelial tight junctions (no paracellular leakage), astrocytic end-feet (metabolic gatekeeping), pericytes (permeability control), and active efflux pumps (P-glycoprotein, ABCB1). Only small lipophilic molecules cross passively; nutrients use specific carriers (GLUT1 for glucose, LAT for amino acids). P-glycoprotein is the MDR pump: it actively extrudes anything that diffuses in, which is why many drugs with good in vitro activity fail in CNS infections or CNS cancers. Circumventricular organs are intentional "holes" in the wall — areas where the brain needs to sample blood directly (area postrema, subfornical organ).

**Cerebellum as error-correction coprocessor**
The cerebellum implements a forward model: given a motor command, predict the sensory consequences, compare to actual, and generate a correction signal before the error reaches consciousness. This is predictive error-coding, equivalent to a Kalman filter running in parallel with the main motor system. Purkinje cells receive the error signal via climbing fibers (inferior olive) and adjust their output through LTD — analogous to gradient descent on motor performance. Cerebellar damage causes timing errors and dysmetria (overshooting), not weakness — the main motor path is intact but untuned.

**Basal ganglia as action selection scheduler**
The direct pathway (Go: cortex → striatum D1 → inhibit GPi → disinhibit thalamus → cortex) releases a selected action. The indirect pathway (NoGo: cortex → striatum D2 → less inhibit GPe → STN → activate GPi → inhibit thalamus) suppresses competing actions. The net architecture is a winner-take-all selector: one action is gated through while others are suppressed — exactly the function of a scheduler that must choose one runnable process from a ready queue. Dopamine from the SNc modulates both pathways: DA release biases toward action (D1 enhanced, D2 suppressed). Parkinson's = insufficient DA = scheduler stuck in suppression mode.

## Cross-References

- `neuroscience/01-NEURONS-SIGNALS.md` - neuron-level signaling substrate.
- `medicine/04-CNS-DRUGS.md` - pharmacologic modulation of neural systems.
- `disease/08-NEUROLOGICAL-PSYCHIATRIC.md` - nervous-system disease map.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Spinal reflex integration | Monosynaptic stretch reflex in spinal cord | Brain modulates reflexes but is not required for arc. |
| Ipsilateral cerebellar ataxia | Cerebellar output maps to same-side body | Corticospinal lesions behave differently. |
| Hypothalamic function boundary | Homeostatic, autonomic, endocrine control | Voluntary movement/language/perception are not hypothalamic. |
| Sympathetic versus parasympathetic spread | Short preganglionic sympathetic chain divergence | Parasympathetic output is more local and targeted. |
| BBB drug crossing | Lipophilic, low MW, not P-gp substrate | Transporters and protein binding complicate the rule. |
| Non-thalamic sensory route | Olfaction to piriform/amygdala | Later olfactory processing still interacts with thalamocortical systems. |

---

## Common Confusion Points

**Broca vs Wernicke's aphasia**
- Broca (frontal, inferior): expressive aphasia — understands, can't produce fluent speech ("knows what wants to say, can't say it")
- Wernicke (posterior temporal): receptive aphasia — fluent speech, doesn't understand, "word salad"
Both in dominant (usually left) hemisphere.

**Dermatome vs myotome**
- Dermatome: skin area innervated by one spinal root (sensory)
- Myotome: muscle group innervated by one spinal root (motor)
Different roots. Disc herniation at L4-5 affects L5 root (not L4) — compresses the exiting root below.

**Spinal shock vs neurogenic shock**
- Spinal shock: transient flaccid paralysis + areflexia immediately after cord transection (lasts days-weeks, then UMN signs emerge)
- Neurogenic shock: cardiovascular instability from loss of sympathetic tone (hypotension + bradycardia — cervical/high thoracic injuries)

**NMDA receptor and memory**
NMDA receptors require both ligand (glutamate) AND depolarization (Mg²⁺ block removed) to open — "coincidence detector." This temporal coincidence is the molecular basis of Hebbian synaptic plasticity and LTP (long-term potentiation), the cellular correlate of memory formation.
