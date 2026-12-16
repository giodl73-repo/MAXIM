---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 09-IMMUNODEFICIENCY.md or promote .proof/backfill/sources/immunology/proof-source/09-IMMUNODEFICIENCY.source.md after review"
proof_original: "09-IMMUNODEFICIENCY.md"
proof_repair_command: "proof backfill 09-IMMUNODEFICIENCY.md --output-source .proof/backfill/sources/immunology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:immunology:immunodeficiency
kind: guide
module: immunology
section: immunology
title: Immunodeficiency and Immune Failure
status: source-custody
source_custody: partial
current_path: immunology/09-IMMUNODEFICIENCY.md
canonical_path: immunology/09-IMMUNODEFICIENCY.md
backsource_ids: [proof-backfill:immunology:09-immunodeficiency, git-history:immunology:09-immunodeficiency]
concepts: [immunodeficiency]
root_concepts: [immunodeficiency]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Immunodeficiency and Immune Failure

## The Big Picture

Primary immunodeficiencies have a genetic basis, while secondary immunodeficiencies are acquired [@immunology-source-09].

```
IMMUNODEFICIENCY: WHEN IMMUNITY IS INSUFFICIENT
=================================================

  TWO CATEGORIES:
  ┌──────────────────────────────────────────────────────────────────┐
  │ PRIMARY IMMUNODEFICIENCY (PID)                                   │
  │   Genetic — born with defect in immune gene                      │
  │   Rare: ~1 in 1,200–2,000 births                                 │
  │   Manifests early in life (usually)                              │
  │   Treatment: Targeted immune replacement / gene therapy          │
  │                                                                  │
  │ SECONDARY (ACQUIRED) IMMUNODEFICIENCY                            │
  │   Caused by external factor:                                     │
  │   HIV infection, chemotherapy, malnutrition, burns,              │
  │   immunosuppressive drugs, extremes of age                       │
  │   Much more common than primary                                  │
  └──────────────────────────────────────────────────────────────────┘

  "INFECTION SUSCEPTIBILITY PATTERN" → DIAGNOSES DEFECT:
  ┌────────────────────────────────────────────────────────────────┐
  │ Recurrent encapsulated bacteria (S. pneumo, H. flu)            │
  │ → Antibody deficiency (low IgG) or complement deficiency       │
  │                                                                │
  │ Recurrent Staph/Gram+ abscesses, poor pus formation            │
  │ → Neutrophil defect (CGD, LAD)                                 │
  │                                                                │
  │ Opportunistic infections (PCP, CMV, candida, mycobacteria)     │
  │ → T cell deficiency (SCID, HIV, DiGeorge)                      │
  │                                                                │
  │ Recurrent Neisseria meningitidis                               │
  │ → Complement C5–9 deficiency (MAC cannot form)                 │
  │                                                                │
  │ Recurrent bacterial + fungal + viral infections (all types)    │
  │ → Combined deficiency (SCID, CVID)                             │
  └────────────────────────────────────────────────────────────────┘
```

---

## Primary Immunodeficiencies

### SCID (Severe Combined Immunodeficiency)

```
  SCID: THE BUBBLE BOY DISEASE
  ==============================

  DEFINITION: Absence of functional T cells AND B cells
              (sometimes NK cells too)
  INCIDENCE: ~1 in 50,000–100,000 births
  NEWBORN SCREENING: Now in all 50 US states (TREC assay)

  GENETIC CAUSES AND MECHANISMS:
  ┌────────────────────────────────────────────────────────────────┐
  │ X-LINKED SCID (most common, ~50% of SCID):                     │
  │   Gene: IL2RG (γc chain, shared by IL-2, IL-4, IL-7, IL-15     │
  │           IL-21 receptors)                                     │
  │   Defect: JAK3 cannot signal → no lymphocyte survival          │
  │   Phenotype: T⁻B⁺NK⁻ (T and NK absent; B cells present but     │
  │              non-functional — no T cell help)                  │
  │                                                                │
  │ ADA SCID (15–20% of SCID):                                     │
  │   Gene: ADA (adenosine deaminase)                              │
  │   Defect: Adenosine accumulates → toxic to lymphocytes         │
  │   Phenotype: T⁻B⁻NK⁻ (all lymphocytes absent)                  │
  │   First gene therapy disease (1990 Ashanti DeSilva             │
  │   trial; modern ADA-SCID gene therapy uses                     │
  │   lentiviral vectors)                                          │
  │                                                                │
  │ RAG1/RAG2 SCID:                                                │
  │   Defect: VDJ recombination impossible → no lymphocytes        │
  │   Phenotype: T⁻B⁻NK⁺                                           │
  │                                                                │
  │ ARTEMIS SCID:                                                  │
  │   Defect: DNA repair of hairpin → cannot complete VDJ          │
  │   Also: Radiation sensitivity (DNA double-strand repair)       │
  └────────────────────────────────────────────────────────────────┘

  TREATMENT:
  ┌────────────────────────────────────────────────────────────────┐
  │ HEMATOPOIETIC STEM CELL TRANSPLANT (HSCT):                     │
  │   Curative if matched donor available                          │
  │   Best results: Matched sibling donor, age <3.5 months         │
  │   Works because: T cells reconstitute from donor HSC           │
  │                                                                │
  │ GENE THERAPY (ADA-SCID and X-SCID):                            │
  │   Remove patient HSCs                                          │
  │   Correct mutation ex vivo (retrovirus or CRISPR)              │
  │   Reinfuse corrected cells                                     │
  │                                                                │
  │   Strimvelis: EMA-approved ex vivo gene therapy for            │
  │   ADA-SCID (2016)                                              │
  │   Lentiviral vector delivering ADA into HSCs                   │
  │                                                                │
  │   Risk: Insertional mutagenesis (retroviral, now mostly        │
  │   replaced by safer lentiviral vectors or CRISPR safe harbor)  │
  └────────────────────────────────────────────────────────────────┘
```

### XLA and CVID (Antibody Deficiencies)

```
  X-LINKED AGAMMAGLOBULINEMIA (XLA)
  ====================================

  GENE: BTK (Bruton's tyrosine kinase)
  ─ Required for B cell development at pro-B → pre-B transition
  ─ Defect: BTK null mutation → B cells don't develop past pro-B
  ─ Phenotype: Absent mature B cells → extremely low all Ig isotypes

  CLINICAL:
  ─ Usually presents at ~6 months (when maternal IgG wanes)
  ─ Recurrent encapsulated bacteria: S. pneumoniae, H. influenzae
  ─ Also susceptible to some enteroviruses (echovirus encephalitis)
  ─ NOT susceptible to opportunistic infections (T cells normal)

  TREATMENT: IVIG (intravenous immunoglobulin) every 3–4 weeks
  ─ Replaces missing IgG; maintains protective titers
  ─ Does not restore B cells (replacement, not cure)

  DRUG CONNECTION: Ibrutinib (first BTK inhibitor) for CLL/MCL
  ─ Ibrutinib mimics XLA-like effect on B cells (B cell lymphomas)
  ─ Second-gen: Acalabrutinib, zanubrutinib (more selective BTK)

  COMMON VARIABLE IMMUNODEFICIENCY (CVID):
  ─ Most common symptomatic antibody deficiency (~1 in 25,000)
  ─ Acquired hypogammaglobulinemia (low IgG, IgA, IgM)
  ─ Diverse genetic causes; often adult-onset
  ─ Mechanism: Failure of B cells to differentiate to plasma cells
  ─ Treatment: IVIG; also watch for autoimmunity (20–25% of CVID)
  ─ PI3K-delta gain-of-function (APDS): 1 of 20+ identified genetic CVID
```

### CGD and LAD (Phagocyte Defects)

```
  PHAGOCYTE DEFECTS
  ==================

  CHRONIC GRANULOMATOUS DISEASE (CGD):
  ─ Gene: CYBB (gp91phox, X-linked; 70%) or others (autosomal)
  ─ Defect: NADPH oxidase complex → no respiratory burst
  ─ Cannot generate superoxide → can't kill catalase-positive bacteria
  ─ Catalase-positive bugs: S. aureus, Aspergillus, Burkholderia
  ─ Clinical: Skin, lymph node, liver, lung abscesses in childhood
  ─ Granulomas: Macrophages can engulf but not kill → granuloma forms
  ─ Treatment: Prophylactic trimethoprim + itraconazole + IFN-γ
               Curative: HSCT or gene therapy

  LEUKOCYTE ADHESION DEFICIENCY (LAD):
  ─ Gene: ITGB2 (CD18, β₂ integrin chain)
  ─ Defect: Absent CD18 → no LFA-1 (CD11a/CD18) or Mac-1
  ─ Leukocytes can't adhere to endothelium → can't migrate to sites
  ─ Clinical: Umbilical cord separation delayed; necrotic wounds
              WITHOUT pus despite massive infection (pus = neutrophils)
  ─ Lab: Extreme neutrophilia in blood (can't leave blood)
  ─ Treatment: HSCT for severe cases
```

---

## HIV/AIDS

```
  HIV: THE ACQUIRED CELLULAR IMMUNODEFICIENCY VIRUS
  ===================================================

  VIROLOGY:
  HIV-1: Lentivirus (retrovirus); genome ~9.7 kb; 9 genes
  Envelope: gp120 + gp41 (trimeric spike on viral surface)
  Entry: gp120 binds CD4 (primary receptor) → conformational change
         → gp120 binds CCR5 or CXCR4 (co-receptor)
         → gp41 mediates membrane fusion → viral entry

  HIV TARGET: CD4+ T cells, macrophages, DCs
  (All express CD4; CCR5 expressed on macrophages + effector T cells)

  REPLICATION CYCLE:
  ┌─────────────────────────────────────────────────────────────────┐
  │ 1. ENTRY: gp120:CD4:CCR5/CXCR4 → fusion → viral core enters     │
  │ 2. REVERSE TRANSCRIPTION: ssRNA → dsDNA (RT enzyme)             │
  │    Error rate: 3×10⁻⁵/base/cycle → rapid mutation → quasispecies│
  │ 3. INTEGRATION: Integrase enzyme → HIV DNA integrated into      │
  │    host genome (PROVIRUS — permanent unless cell eliminated)    │
  │ 4. LATENCY: Provirus transcriptionally silent in resting T cells│
  │    Reservoir: Long-lived memory CD4 T cells                     │
  │ 5. REACTIVATION: T cell stimulation → NF-κB → HIV LTR → tx      │
  │ 6. TRANSCRIPTION: Nuclear mRNA → protein production             │
  │ 7. ASSEMBLY: Gag, Pol, Env proteins assemble at membrane        │
  │ 8. BUDDING + MATURATION: Protease cleaves Gag → mature virion   │
  └─────────────────────────────────────────────────────────────────┘

  HIV DISEASE COURSE:
  ┌────────────────────────────────────────────────────────────────┐
  │ ACUTE (2–4 weeks post infection):                              │
  │   Massive viral replication: viral load 10⁶–10⁸ copies/mL      │
  │   CD4 count drops dramatically                                 │
  │   Flu-like illness (fever, rash, lymphadenopathy)              │
  │   Immune response partially controls virus                     │
  │   "Viral set point" established: viral load falls to 10³–10⁵   │
  │                                                                │
  │ CHRONIC (years to decades, untreated):                         │
  │   Gradual CD4 T cell depletion                                 │
  │   CD4 <500: Mild immune compromise                             │
  │   CD4 <200: AIDS (CDC definition)                              │
  │   Ongoing viral replication even when clinically asymptomatic  │
  │                                                                │
  │ AIDS:                                                          │
  │   AIDS-defining conditions: PCP, CMV retinitis, MAC, Toxo,     │
  │   cryptococcal meningitis, Kaposi sarcoma, HIV wasting         │
  │   Median time from infection to AIDS (untreated): ~10 years    │
  └────────────────────────────────────────────────────────────────┘

  ANTIRETROVIRAL THERAPY (ART):
  ┌────────────────────────────────────────────────────────────────┐
  │ DRUG CLASSES:                                                  │
  │ NRTIs: Block reverse transcriptase (chain terminator)          │
  │        Tenofovir (TDF/TAF), emtricitabine, lamivudine, ABC     │
  │ NNRTIs: Non-competitive RT inhibitors                          │
  │         Efavirenz, rilpivirine, doravirine                     │
  │ PIs: Protease inhibitors                                       │
  │      Ritonavir (boosting), darunavir, atazanavir               │
  │ INSTIs: Integrase strand transfer inhibitors (most modern)     │
  │         Dolutegravir, bictegravir, cabotegravir                │
  │ Entry inhibitors: Maraviroc (CCR5 antagonist), ibalizumab      │
  │ Fusion inhibitors: Enfuvirtide (gp41 peptide)                  │
  │                                                                │
  │ CURRENT STANDARD: 2 NRTI + 1 INSTI (bictegravir or doluteg.)   │
  │ Once-daily single pill: Biktarvy (B/F/TAF)                     │
  │                                                                │
  │ RESULT OF ART:                                                 │
  │   Viral suppression <50 copies/mL                              │
  │   CD4 recovery (>500/μL in most)                               │
  │   Near-normal life expectancy                                  │
  │   Undetectable = Untransmittable (U=U): no sexual transmission │
  └────────────────────────────────────────────────────────────────┘

  WHY HIV IS NOT CURABLE (yet):
  ─ Latent reservoir: Resting CD4 memory T cells with integrated HIV
  ─ Long half-life: 43 years for latent cell pool → never clears
  ─ "Shock and kill": Activate reservoir + kill = being tested
  ─ Berlin Patient: Allogeneic HSC transplant with CCR5Δ32 donor
    → cured HIV (~2009); replicated in London, Dusseldorf patients
  ─ Gene therapy: CCR5 knockout via CRISPR in HSCs (trials ongoing)
```

---

## Transplant Immunology

```
  TRANSPLANT IMMUNOLOGY: PREVENTING REJECTION
  =============================================

  REJECTION TYPES:
  ┌────────────────────────────────────────────────────────────────┐
  │ HYPERACUTE REJECTION (minutes–hours):                          │
  │   Pre-formed antibodies against donor HLA or ABO               │
  │   → Complement activation → vessel occlusion → organ death     │
  │   Prevention: ABO matching + crossmatch test (donor cells +    │
  │               recipient serum → no complement activation = OK) │
  │                                                                │
  │ ACUTE REJECTION (days–weeks):                                  │
  │   T cell-mediated: Donor DCs present alloantigens to host T    │
  │   B cell-mediated: Anti-donor HLA antibodies (AMR)             │
  │   Treatment: High-dose steroids; antithymocyte globulin (ATG)  │
  │              Plasmapheresis + IVIG for AMR                     │
  │                                                                │
  │ CHRONIC REJECTION (months–years):                              │
  │   Slow fibrosis, vasculopathy → organ dysfunction              │
  │   Not reversible; major cause of long-term allograft loss      │
  └────────────────────────────────────────────────────────────────┘

  IMMUNOSUPPRESSION REGIMEN (typical solid organ transplant):
  ┌────────────────────────────────────────────────────────────────┐
  │ CALCINEURIN INHIBITORS (CNIs):                                 │
  │   Cyclosporin A, Tacrolimus (FK506)                            │
  │   Block calcineurin → NFAT blocked → no IL-2 → T cells off     │
  │   Tacrolimus: 100x more potent than cyclosporin                │
  │   Side effects: Nephrotoxicity, hypertension, neurotoxicity    │
  │                                                                │
  │ ANTIMETABOLITES:                                               │
  │   Mycophenolate mofetil (MMF): Blocks IMPDH → no guanosine     │
  │   → lymphocytes can't proliferate                              │
  │                                                                │
  │ CORTICOSTEROIDS:                                               │
  │   NF-κB suppression → broad anti-inflammatory                  │
  │   Minimize dose over time (side effects: osteoporosis, DM)     │
  │                                                                │
  │ mTOR INHIBITORS:                                               │
  │   Sirolimus (rapamycin), everolimus                            │
  │   mTOR complex 1 → blocks IL-2-driven T cell cycle entry       │
  │   Alternative to CNI; also anti-proliferative (tumor risk ↓)   │
  │                                                                │
  │ COSTIMULATION BLOCKADE:                                        │
  │   Belatacept (CTLA-4-Ig): Blocks CD28:B7 → T cell anergy       │
  │   Better renal function than calcineurin inhibitors            │
  └────────────────────────────────────────────────────────────────┘

  HLA MATCHING:
  Better HLA match → lower rejection rate → longer graft survival
  For kidney: Match HLA-A, B, DR (6 allele match ideal)
  For HSCT: HLA typing critical (MHC II → CD4 recognition)
```

---

## Immunosenescence

```
  IMMUNOSENESCENCE: AGING OF THE IMMUNE SYSTEM
  =============================================

  KEY CHANGES WITH AGE:
  ┌────────────────────────────────────────────────────────────────┐
  │ THYMUS:                                                        │
  │   Involutes progressively from puberty (70-90% by age 70)      │
  │   Fewer new naïve T cells exported                             │
  │   → Naïve T cell pool shrinks; Memory/effector expand          │
  │   → Less diversity → less capacity to respond to new antigens  │
  │                                                                │
  │ T CELLS:                                                       │
  │   Accumulation of CD28⁻ T cells (senescent, low co-stimulation)│
  │   KLRG1+ terminally differentiated memory cells predominate    │
  │   Fewer naïve T cells → reduced vaccine responses              │
  │   Cytomegalovirus (CMV): Drives terminal differentiation of    │
  │   large CD8 T cell clones that "fill up" the repertoire        │
  │                                                                │
  │ B CELLS:                                                       │
  │   Fewer B cell precursors from bone marrow                     │
  │   Reduced antibody affinity maturation                         │
  │   Reduced class switching capacity                             │
  │   → Reduced vaccine response, especially to novel antigens     │
  │                                                                │
  │ INNATE IMMUNITY:                                               │
  │   "Inflammaging": Baseline low-grade chronic inflammation      │
  │   Elevated CRP, IL-6, TNF in elderly → contributes to CVD,     │
  │   neurodegeneration, cancer (NLRP3 inflammatory tone ↑)        │
  │   Macrophage phagocytic capacity reduced                       │
  │   NK cell cytotoxicity reduced                                 │
  └────────────────────────────────────────────────────────────────┘

  CLINICAL IMPLICATIONS:
  ─ Elderly respond poorly to influenza vaccine → high-dose Fluzone
  ─ Shingles risk increases with age → VZV-specific CD4 immunity wanes
  ─ SHINGRIX uses AS01B adjuvant → 97% efficacy even in >80 yr
  ─ COVID-19 severity increased with age → innate/adaptive both impaired
  ─ Novel antigens (new pathogens) → very poor response in very old

  INFLAMMAGING THERAPEUTIC TARGET:
  Anti-IL-6, NAD+ precursors, rapamycin (mTOR): Under investigation
  Physical exercise: Reduces IL-6, preserves T cell repertoire
  CMV: If vaccine against CMV could prevent immunosenescent exhaustion
       of T cell repertoire (active research)
```

---

## Cross-References

- `immunology/02-ADAPTIVE-IMMUNITY.md` — adaptive immune components lost in immunodeficiency.
- `immunology/01-INNATE-IMMUNITY.md` — innate defects and barrier/recognition failures.
- `microbiology/06-PATHOGEN-MECHANISMS.md` — opportunistic infection mechanisms.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Encapsulated bacterial susceptibility | Antibody deficiency | Complement and splenic defects can look similar. |
| Catalase-positive infections | NADPH oxidase defect | CGD classically includes Staph and Aspergillus. |
| No pus at infection sites | Leukocyte adhesion defect | Neutrophils exist but cannot reach tissue. |
| Recurrent Neisseria | Terminal complement/MAC deficiency | C5-C9 defects spare many other pathways. |
| Broad opportunistic infections | T-cell deficiency | Combined defects are usually more severe than isolated B-cell defects. |
| Male child with low all Ig | BTK mutation/XLA | Maternal IgG can delay presentation. |
| Adult low IgG/IgA/IgM | CVID-like plasma-cell failure | CVID is heterogeneous and exclusionary. |
| CD4 below 200 with OIs | HIV/AIDS pattern | CD4 count is risk stratification, not the whole immune state. |
| Post-transplant infections | Iatrogenic immunosuppression | Risk tracks drug combination and time since transplant. |
| Late poor vaccine response | Immunosenescence | Aging affects innate, B-cell, and T-cell arms together. |

---

## Immunodeficiency as Fault-Tree Analysis and Rootkit Persistence

```
INFECTION SUSCEPTIBILITY PATTERN ↔ FAULT-TREE ANALYSIS
──────────────────────────────────────────────────────────────────────────────
PRINCIPLE:
  Infection susceptibility pattern = symptom fingerprint that localizes which
  immune subsystem is down.

  The immune system has four major layers:
  [Antibody] → [Complement] → [Phagocytes] → [T cells]
  Each layer covers different pathogen classes.
  Failure of layer X → recurrent infections in class X's coverage zone.

FAULT-TREE MAP:
  ┌───────────────────────────────────────────────────────────────────────┐
  │ Infection type          → Subsystem down    → Primary defect          │
  ├───────────────────────────────────────────────────────────────────────┤
  │ Encapsulated bacteria   → Antibody layer    → XLA, CVID, hyper-IgM  │
  │ (S. pneumo, H. flu,     (opsonization       BTK, IGHM mutations      │
  │ N. meningitidis)        required)                                      │
  ├───────────────────────────────────────────────────────────────────────┤
  │ Recurrent Neisseria     → Complement C5–9   → Terminal complement     │
  │ (bacteremia, meningitis) (MAC required for  deficiency                │
  │                          Neisseria killing)                           │
  ├───────────────────────────────────────────────────────────────────────┤
  │ Catalase+ bacteria      → Phagocyte burst   → CGD (NADPH oxidase)   │
  │ (Staph, Aspergillus,    (ROS needed to                               │
  │ Burkholderia)            kill post-phagocyte)                         │
  ├───────────────────────────────────────────────────────────────────────┤
  │ Infection sites w/o pus → Neutrophil traffic → LAD (CD18/integrin)    │
  │ (wounds don't heal,      (neutrophils can't  Neutrophilia in blood    │
  │ delayed cord separation) reach tissue)       = diagnostic giveaway    │
  ├───────────────────────────────────────────────────────────────────────┤
  │ PCP, CMV, Candida,       → T cell layer     → SCID, HIV/AIDS,       │
  │ Mycobacteria, Crypto     (intracellular      DiGeorge, CD40L         │
  │ (opportunistic spectrum) killing requires    deficiency              │
  │                          T cell help)                                 │
  └───────────────────────────────────────────────────────────────────────┘

  CLINICAL USE: Like fault-tree analysis in reliability engineering —
  the pattern of failures identifies which component is missing without
  needing to inspect every component directly.

  KEY ASYMMETRY: XLA patients (no B cells) are NOT susceptible to
  intracellular organisms (T cells intact) — the fault is only in the
  antibody-dependent pathogen coverage zone.

HIV LATENT RESERVOIR ↔ ROOTKIT IN FIRMWARE / RING-0
──────────────────────────────────────────────────────────────────────────────
THE PROBLEM:
  ART (antiretroviral therapy) suppresses HIV to <50 copies/mL (undetectable)
  Immune system recovers. Viral production stops.
  If ART is stopped: HIV rebounds within 2–4 weeks.

WHERE IS IT HIDING?
  HIV integrates as proviral DNA into the genome of resting memory CD4 T cells.
  Resting memory T cells:
    - Do not transcribe HIV (provirus is transcriptionally silent)
    - Express no viral proteins → invisible to cytotoxic T cells
    - Have half-lives of YEARS to DECADES (>40-year half-life for latent pool)

ROOTKIT ANALOGY:
  ART = runtime malware detection (removes active processes, blocks replication)
  Latent reservoir = rootkit in firmware:
    - Below the OS (immune system) detection threshold
    - Not active during normal operation → no signature to detect
    - Survives OS reinstalls (ART cessation) and re-emerges on next boot

  PERSISTENCE MECHANISM:
  Homeostatic proliferation: Memory T cells divide slowly to maintain pool size
  When they divide → daughter cells inherit the integrated HIV genome
  → Reservoir self-renews without any HIV replication (ART doesn't block this)
  = Rootkit that copies itself when the host page-faults into memory manager

CURE ATTEMPTS = FIRMWARE REMEDIATION:
  "Shock and kill": Activate latent reservoir (latency-reversing agents)
    then immune system kills exposed cells
    → Problem: not all latent cells activate simultaneously; cytotoxicity incomplete
    → Analogous to: trigger all rootkit dormant code, then AV scans — partial

  "Block and lock": Make latent cells permanently silent — accept persistence,
    prevent reactivation → analogous to: sandbox the firmware in read-only memory

  Berlin Patient (Timothy Ray Brown, 2009):
    Allogeneic HSCT from donor homozygous for CCR5Δ32 (deletion of HIV co-receptor)
    → Essentially: replace the OS on firmware that removes the rootkit's entry vector
    → CCR5-deficient T cells cannot be infected by CCR5-tropic HIV
    → Functionally cured (HIV DNA undetectable 12+ years later)

  CRISPR approach: Excise integrated proviral DNA from genome
    = Direct firmware rewrite to remove rootkit code
    → Technical challenge: efficiency across all latently infected cells (billions)
──────────────────────────────────────────────────────────────────────────────
```

## Common Confusion Points

**SCID phenotypes vary widely**: X-linked SCID (IL2RG): T⁻B⁺NK⁻. RAG SCID: T⁻B⁻NK⁺. ADA SCID: T⁻B⁻NK⁻. The phenotype tells you where in development the block is. But all are clinically SCID (no functioning T cells → fatal without treatment).

**HIV latency is the barrier to cure**: ART suppresses viral replication to <50 copies/mL. But HIV DNA is integrated into the genome of long-lived resting memory T cells. These cells don't express viral proteins → invisible to immune system. If ART is stopped, virus rebounds from this reservoir within weeks. The latent reservoir is the fundamental barrier; current ART does not eliminate it.

**Graft-versus-host disease (GVHD) vs. rejection**: In solid organ transplant: Host immune cells attack DONOR organ (rejection). In bone marrow transplant (HSCT): Donor immune cells attack HOST tissues (GVHD). These are opposite problems. GVHD affects skin, gut, liver, and can be life-threatening. Ironically, some GVH effect (graft-versus-leukemia) helps cure the underlying leukemia.

**Immunodeficiency + autoimmunity co-occur**: Paradoxical but true. CVID patients have 20–25% incidence of autoimmune disease (autoimmune hemolytic anemia, thrombocytopenia). Loss of normal B cell regulation disrupts tolerance checkpoints. Wiskott-Aldrich, APECED, IPEX all combine immune deficiency with autoimmunity.
