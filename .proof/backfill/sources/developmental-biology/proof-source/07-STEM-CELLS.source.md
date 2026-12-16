---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 07-STEM-CELLS.md or promote .proof/backfill/sources/developmental-biology/proof-source/07-STEM-CELLS.source.md after review"
proof_original: "07-STEM-CELLS.md"
proof_repair_command: "proof backfill 07-STEM-CELLS.md --output-source .proof/backfill/sources/developmental-biology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:developmental-biology:stem-cells
kind: guide
module: developmental-biology
section: developmental-biology
title: Stem Cells: Pluripotency and Differentiation
status: source-custody
source_custody: partial
current_path: developmental-biology/07-STEM-CELLS.md
canonical_path: developmental-biology/07-STEM-CELLS.md
backsource_ids: [proof-backfill:developmental-biology:07-stem-cells, git-history:developmental-biology:07-stem-cells]
concepts: [stem, cells]
root_concepts: [stem, cells]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Stem Cells: Pluripotency and Differentiation

## The Big Picture

Stem cells can renew themselves and generate differentiated cells. The range of cell types they can produce varies with the kind of stem cell [@nih-stem-cell-basics].

Stem cells are defined by two properties: self-renewal (can make more stem cells) and potency (can generate differentiated cell types). The hierarchy from totipotent zygote to committed progenitor is a one-way cascade under normal conditions — until reprogramming broke that assumption.

```
+──────────────────────────────────────────────────────────────────+
|              STEM CELL POTENCY HIERARCHY                         |
|                                                                  |
|  TOTIPOTENT: Can make ALL cell types including trophectoderm     |
|  Zygote, 2-cell blastomere                                       |
|       ↓                                                          |
|  PLURIPOTENT: Can make all embryonic cell types (3 germ layers)  |
|  Epiblast, ESC, iPSC                                             |
|       ↓                                                          |
|  MULTIPOTENT: Can make all types within a tissue/lineage         |
|  HSC (all blood), NSC (neurons + glia + oligodendrocytes)        |
|       ↓                                                          |
|  OLIGOPOTENT: 2-3 lineages                                       |
|  Common myeloid progenitor (CMP): myeloid cell types             |
|       ↓                                                          |
|  UNIPOTENT: One cell type                                        |
|  Spermatogonial stem cell (sperm only)                           |
|       ↓                                                          |
|  TERMINALLY DIFFERENTIATED: No further division in most cases    |
|  Neurons, cardiomyocytes, erythrocytes                           |
+──────────────────────────────────────────────────────────────────+
```

---

## Engineering Bridge: Stem Cells as Typed Objects with Environmental Injection

The stem cell system is a class hierarchy with narrowing type constraints and environment-injected behavior.

```
  STEM CELL BIOLOGY             CS / SYSTEMS PARALLEL
  ──────────────────────────────────────────────────────────────────────
  Potency hierarchy             Type hierarchy with narrowing casts:
  Totipotent → Pluripotent       Totipotent = base class (implements all
  → Multipotent → Unipotent      interfaces). Each step down narrows the
                                 interface. A multipotent HSC implements
                                 {Myeloid, Lymphoid} but not {Neural}.
                                 Differentiation = irreversible downcast.
                                 Yamanaka iPSC = upcast back to base class
                                 (was thought to be prohibited — it isn't).

  Stem cell niche               Dependency injection / IoC:
  (HSC niche: CXCL12, SCF, TPO) The cell's behavior is not intrinsic alone.
                                 The niche injects the signals that maintain
                                 stem cell identity. Remove the niche →
                                 cell differentiates. The niche IS the
                                 runtime environment.

  Bivalent chromatin            Feature flags on developmental genes:
  (H3K4me3 + H3K27me3 at        Genes are "poised": the activating mark
  developmental genes in ESCs)   (H3K4me3) is set, but the silencing mark
                                 (H3K27me3) keeps them off. Neither fully
                                 on nor off — exactly a feature flag that
                                 can be quickly toggled. EZH2 writes
                                 H3K27me3 (set to disabled); KDM6 removes it
                                 (remove disabled flag → gene activates).

  Asymmetric stem cell division  Fork with different inheritance:
  (one stem + one progenitor)    Self-renewal: one daughter inherits the
                                 full stem cell identity (niche contact
                                 maintained, Notch signal). Other daughter
                                 drifts away → reduced niche → differentiates.
                                 Asymmetric distribution of fate determinants
                                 during mitosis (e.g., Numb in Drosophila).

  Clonal competition and niche   Resource contention with eviction:
  replacement                    Stem cells compete for limited niche space.
                                 Fitter clone (higher Wnt signal, APC mutation)
                                 → expands, evicts wild-type neighbors.
                                 Cancer initiation: winner-takes-all niche
                                 competition after first oncogenic mutation.
  ──────────────────────────────────────────────────────────────────────
```

---

## Embryonic Stem Cells (ESCs)

```
ESC DERIVATION AND PROPERTIES
───────────────────────────────
  Source: Inner cell mass (ICM) of blastocyst
  Derivation: Isolated ICM + LIF/FGF2/BMP4 signaling → ESC lines
  Key properties:
    Self-renewal: Indefinite proliferation (rare among mammalian cells)
    Pluripotency: Differentiate into any somatic cell type
    Normal karyotype (if properly cultured)
    Unique gene expression: Oct4, Sox2, Nanog, KLF4, Rex1...

PLURIPOTENCY TRANSCRIPTION FACTOR NETWORK
  OCT4 (Pou5f1): Homeodomain TF; essential for ICM identity.
                 Oct4 KO → no ICM → trophectoderm only.
  SOX2: HMG-box TF; redundant in ICM but required for epiblast.
  NANOG: Homeobox TF; prevents primitive endoderm fate.
         Nanog KO → only primitive endoderm from ICM (no epiblast).

  The core circuit:
    Oct4, Sox2, Nanog → activate each other (mutual reinforcement)
    Oct4, Sox2, Nanog → repress differentiation genes
    Oct4, Sox2, Nanog → activate themselves (auto-regulatory loops)
    This creates a self-sustaining pluripotency state.

  BISTABILITY
  Oct4-Sox2-Nanog and Cdx2 (TE) are mutually repressive switches.
  Inside cell: Oct4 high → Cdx2 low → ICM.
  Outside cell: Hippo signaling → Cdx2 activates → Oct4 repressed → TE.
  Two stable states, not a continuum.

EPIGENETIC STATE OF ESCs
  Bivalent chromatin domains: simultaneously H3K4me3 (active) + H3K27me3 (repressive).
  Developmental genes: in bivalent state → poised but not active.
  Upon differentiation: Lose H3K27me3 (become active) OR lose H3K4me3 (silenced).
  This bivalency allows rapid, coherent activation or silencing upon differentiation.
```

---

## Pluripotency States

```
NAIVE vs PRIMED PLURIPOTENCY
──────────────────────────────
  TWO DISTINCT PLURIPOTENT STATES:

  NAIVE (pre-implantation epiblast):
    Mouse: LIF + 2i conditions (MEK inhibitor + GSK3 inhibitor)
    Human naive: more recently established (2015+)
    Properties:
      Both X chromosomes active (female cells)
      Can contribute to chimera (mouse)
      Global DNA hypomethylation
      Bivalent genes poised
      Express Rex1, Dppa3, Klf4

  PRIMED (post-implantation epiblast = EpiSC):
    Human ESCs are mostly in this state
    Properties:
      One X inactivated (female)
      Cannot contribute to mouse chimera
      FGF/Activin dependent
      Higher DNA methylation
      Partially restricted gene expression

  THE GROUND STATE
  Naive pluripotency with 2i: "ground state" — remove all external lineage signals.
  Result: Uniform, stable pluripotency; least differentiation-prone.
  Alternative to serum/LIF: more uniform, less noisy.

TRANSITION: NAIVE → PRIMED → DIFFERENTIATION
  Naive → Primed: FGF/ERK activation, X inactivation, global methylation.
  Primed → Differentiation: Lineage-specific signals (BMP, Wnt, Activin/Nodal, FGF)
  → Remove Sox2, Nanog, Oct4 from lineage genes → activate germ-layer TFs.
```

---

## Hematopoietic Stem Cells (HSCs)

```
THE HEMATOPOIETIC HIERARCHY
─────────────────────────────
  HSC (Long-term, LT-HSC)
     │  Self-renewal: Years
     │  Location: Bone marrow niche
     ↓
  Short-term HSC (ST-HSC)
     │  Limited self-renewal
     ↓
  ┌───────────────────────────────────┐
  │ Multipotent Progenitor (MPP)      │
  └───┬───────────────────────────────┘
      │
  ┌───┴──────────────────┐
  │                      │
  CMP                   CLP
  (Common Myeloid)      (Common Lymphoid)
  │                      │
  ├── Granulocyte-         ├── B-cell progenitor → B cells/plasma cells
  │   monocyte prog        ├── T-cell progenitor → T cells (thymus)
  │   → neutrophils,       └── NK progenitor → NK cells
  │   monocytes, macrophages
  ├── MEP (megakaryocyte-erythroid)
      → Red blood cells (erythrocytes)
      → Platelets (from megakaryocytes)

DAILY PRODUCTION
  Humans: ~500 billion blood cells/day from HSCs.
  Erythrocytes: 200 billion/day; each lives ~120 days.
  Neutrophils: ~100 billion/day; each lives hours.
  HSC quiescence: Most HSCs are dormant (G0); activated for reconstitution.

HSC NICHE (BONE MARROW)
  Endosteal niche: Osteoblasts secrete CXCL12 → CXCR4 on HSC → retention.
  Perivascular niche: Sinusoidal endothelial cells + Leptin receptor+ MSCs.
  Signals maintaining HSC:
    CXCL12 (CXCR4): retention + quiescence
    SCF/KitL (Kit): survival/proliferation
    Thrombopoietin/Mpl: self-renewal
    Angiopoietin-1 (Tie2): quiescence
  Exiting niche: G-CSF → CXCL12 downregulation → HSC mobilization to blood.
  Clinical: Plerixafor (CXCR4 antagonist) + G-CSF → HSC mobilization for transplant.
```

---

## Neural Stem Cells (NSCs)

```
ADULT NEUROGENESIS
───────────────────
  Historically believed: No new neurons in adult brain.
  Now established (in rodents): Two neurogenic niches in adult brain.

  1. SUBVENTRICULAR ZONE (SVZ)
     Radial glia-like NSC → transit amplifying progenitors → neuroblasts
     → Migrate along rostral migratory stream → olfactory bulb
     → Granule cells + periglomerular interneurons

  2. SUBGRANULAR ZONE (SGZ) in Hippocampus
     Radial glia-like NSC → IPC → newborn dentate granule neurons
     → Integrate into existing hippocampal circuits
     → Function: Memory formation, pattern separation

  HUMAN NEUROGENESIS DEBATE
  Rodent: well established.
  Human: controversial.
  Spalding et al. (2013, ¹⁴C dating): ~700 new neurons/day in human hippocampus.
  Sorrells et al. (2018): No newborn neurons in adult human hippocampus.
  Boldrini et al. (2018): Neurogenesis persists into 8th decade.
  Status: Debated; methodological issues in detecting rare newborn neurons.

NSC REGULATION
  Quiescence maintained by: Notch, BMP4 (from SVZ astrocytes)
  Activation: FGF2, EGF, VEGF, Shh
  Differentiation: BDNF, NT-3 (neurotrophin) → neuronal fate
  Oligodendrocyte: PDGF, T3 (thyroid hormone)
  Astrocyte: CNTF, LIF (JAK-STAT)
```

---

## Intestinal Stem Cells: The Prototypical Adult Tissue Stem Cell

```
INTESTINAL CRYPT STEM CELL NICHE
──────────────────────────────────
  Columnar basal crypt cells (CBCs): Lgr5+ cells at crypt base.
  Rapidly cycling (~daily). Self-renewing + multipotent.
  Lgr5: R-spondin receptor. Marks active stem cells.
  Turn over every 3-5 days (entire intestinal epithelium).

  NICHE SIGNALS
  Wnt:  Paneth cells at crypt base secrete Wnt3, Wnt11
        + R-spondin (RSPO1/3) from stromal cells → ↑Frizzled
        → β-catenin → stem cell maintenance
  Notch: Paneth cells express Dll4 → Notch on CBC → HES1 → absorptive fate
  EGF:  Mesenchyme + Paneth → EGFR → proliferation
  BMP:  From villus mesenchyme → inhibit Wnt → differentiation toward villus

  LGAIN HIERARCHY
  LGR5+ CBC → TA cells (transit amplifying, rapid cycling) →
  Mature cells: enterocytes, goblet cells, enteroendocrine, Paneth (±tuft cells)
  Paneth cells: at crypt base, provide niche signals BACK to LGR5+ cells
  (amazing feedback: the differentiated Paneth cell maintains its own progenitor)

ORGANOIDS (mini-guts)
  Sato et al. (2009): Isolated LGR5+ cells + Wnt/Rspondin/EGF/Noggin → 3D crypt organoids.
  Self-organizing intestinal epithelium in Matrigel.
  Applications:
    Disease modeling: IBD, colorectal cancer
    Drug screening: personalized (patient-derived organoids)
    Regenerative medicine: transplant organoid-derived epithelium (clinical trials)
```

---

## Stem Cell Fate Control: Key Concepts

```
SYMMETRIC vs ASYMMETRIC DIVISION
──────────────────────────────────
  SYMMETRIC: Daughter cells both same fate.
    → Expansion: 1 stem cell → 2 stem cells (amplify pool)
    → Depletion: 1 stem cell → 2 differentiated (exhaust pool)

  ASYMMETRIC: Daughters have different fates.
    → Stem cell homeostasis: 1 stem cell → 1 SC + 1 progenitor
    Mechanism: Unequal segregation of cell-fate determinants.
    Drosophila neuroblast: Numb + Prospero segregate basally → daughter differentiates.

THE NICHE CONCEPT
  Schofield (1978) coined "niche": microenvironment that maintains stem cell identity.
  Remove cell from niche → differentiation.
  Transplant into a niche → stem cell renewal.
  The niche is as important as the cell.

COMPETITION AMONG STEM CELLS
  Stem cells compete for niche space.
  "Supercompetitors": higher fitness → displace weaker stem cells.
  Relevant to cancer initiation: oncogenic mutation in one stem cell → competitive advantage → clonal expansion.
  Colon cancer: APC mutation in one LGR5+ cell → Wnt gain → outcompetes normal cells → clone.
```

---

## Cancer Stem Cells (CSC Hypothesis)

```
CANCER STEM CELL HYPOTHESIS
─────────────────────────────
Hypothesis: Tumors are maintained by a small subpopulation of cells with
stem-like properties (self-renewal, differentiation capacity). These CSCs
are responsible for therapy resistance, metastasis, and relapse.

EVIDENCE FOR THE CSC MODEL
  Bonnet & Dick (1997): Only CD34+CD38- AML cells could engraft immunodeficient
  mice → only a subset had "leukemia-initiating" capacity.
  Clarke et al. (2003): Breast cancer CD44+CD24-low cells had >100× higher
  tumor-initiating capacity vs. CD44-CD24+ cells.
  Glioblastoma (Singh et al. 2004): CD133+ cells initiated tumors at 100 cells;
  CD133- cells failed at 100,000 cells.

CSC MARKERS (by cancer type, approximate)
  Breast cancer:     CD44+, CD24-/low, ALDH1+ (ALDH1A1 activity)
  Leukemia (AML):    CD34+, CD38-, CD123+
  Glioblastoma:      CD133+ (Prominin-1), SOX2, nestin
  Colorectal cancer: LGR5+ (intestinal stem cell marker)
  Pancreatic cancer: CD44+, CD24+, ESA+

THERAPY RESISTANCE MECHANISMS
  1. Quiescence: many CSCs are slow-cycling → spared by chemotherapy
     (which targets rapidly dividing cells)
  2. ABC transporters: CSCs overexpress MDR1 (P-gp), BCRP → drug efflux
  3. Anti-apoptotic upregulation: BCL-2, BCL-XL high in CSCs
  4. DNA damage repair: CSCs have enhanced DDR capacity (Rad51, ATM)
  5. Reactive oxygen species: CSCs maintain low ROS via enhanced antioxidant
     → resist oxidative-stress-mediated killing

CLINICAL IMPLICATIONS
  Traditional therapy kills the bulk tumor (non-CSC, highly proliferative)
  → rapid initial response → relapse from surviving CSCs.
  CSC-targeted approaches:
    Differentiation therapy: ATRA in APL (forces CSC differentiation → gone)
    CSC surface markers: anti-CD44, anti-CD133 antibodies + ADCs
    Notch/Hedgehog/Wnt inhibitors: target CSC maintenance pathways
    BET bromodomain inhibitors: disrupt MYC → CSC self-renewal suppressed

CAVEATS AND CONTROVERSY
  Plasticity: Non-CSC cells can acquire CSC traits (especially after chemo)
  → the hierarchy is not fixed. Markers are imperfect. The degree to which
  the CSC model applies varies by tumor type. In some tumors, all cells may
  be tumorigenic in permissive conditions (stochastic model vs. hierarchical model).
```

---

## Cross-References

- `developmental-biology/08-IPSCS.md` - induced pluripotency as engineered stem-cell state.
- `developmental-biology/09-REGENERATION.md` - repair and replacement using stem-cell programs.
- `biology/02-CELL-BIOLOGY.md` - cell-cycle and differentiation substrate.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| ESC use | Unlimited pluripotency with LIF/FGF2/Activin conditions | Clinical use faces differentiation and tumor-risk controls. |
| iPSC use | Patient-specific pluripotency | Epigenetic memory and somatic mutations matter. |
| HSC transplant logic | LT-HSC multipotency with CXCL12/SCF/TPO niche | HSCs do not normally make non-blood tissues. |
| Adult NSC capacity | Limited CNS multipotency with FGF2/EGF/Notch | Human adult neurogenesis remains debated. |
| Intestinal organoid source | LGR5+ Wnt/EGF/Notch-dependent stem cells | In vitro organoids simplify immune and stromal context. |
| Muscle repair stem cell | Quiescent satellite cell activated by injury | Chronic disease can exhaust or mispattern repair. |

---

## Common Confusion Points

**"ESC vs iPSC — functionally equivalent?"**
Largely yes in terms of potency, but not identical. iPSCs retain some epigenetic memory of the somatic cell they came from. Residual methylation patterns can bias differentiation toward the original cell type. This fades over multiple passages. Additionally, iPSCs carry all mutations from the patient's somatic cells (accumulate with age). For modeling genetic diseases: iPSCs are essential. For clinical therapy: the epigenetic and mutational state of the starting cell matters.

**"If HSCs can make all blood cells, why can't they make liver cells?"**
In normal homeostasis: No. HSC commitment → hematopoietic lineage. The HSC niche + intrinsic epigenetic state locks it into hematopoietic programs. In extreme injury models (parabiosis, bone marrow transplant + CCl4 liver injury): rare events where hematopoietic cells contribute to liver epithelium occur by cell fusion (not transdifferentiation). Genuine transdifferentiation requires reprogramming interventions.

**"Adult neurogenesis debate — does it matter clinically?"**
Substantially. If the human hippocampus generates new neurons throughout life, then: depression may involve reduced neurogenesis (SSRIs promote neurogenesis — this may be a mechanism); exercise (proven neurogenesis stimulus in rodents) has additional benefit; traumatic brain injury has recovery potential via new neurons. If adult human neurogenesis is minimal, these mechanisms don't apply. The debate has real therapeutic implications.
