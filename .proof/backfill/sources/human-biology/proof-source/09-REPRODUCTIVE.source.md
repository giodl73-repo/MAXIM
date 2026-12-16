---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 09-REPRODUCTIVE.md or promote .proof/backfill/sources/human-biology/proof-source/09-REPRODUCTIVE.source.md after review"
proof_original: "09-REPRODUCTIVE.md"
proof_repair_command: "proof backfill 09-REPRODUCTIVE.md --output-source .proof/backfill/sources/human-biology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:human-biology:reproductive
kind: guide
module: human-biology
section: human-biology
title: Reproductive System
status: source-custody
source_custody: partial
current_path: human-biology/09-REPRODUCTIVE.md
canonical_path: human-biology/09-REPRODUCTIVE.md
backsource_ids: [proof-backfill:human-biology:09-reproductive, git-history:human-biology:09-reproductive]
concepts: [reproductive]
root_concepts: [reproductive]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Reproductive System

## The Big Picture

Meiosis reduces chromosome number during the production of gametes. A typical mature human gamete carries one set of 23 chromosomes [@openstax-ap-27-1-anatomy-and-physiology-of-the-testicular-reproductive-system].

```
REPRODUCTIVE SYSTEM: Gametogenesis + Hormonal signaling + Fertilization + Development

MALE                                    FEMALE
Continuous gametogenesis                Fixed gamete pool (follicles from fetal life)
74-day spermatogenesis cycle            28-day cyclic ovulation
HPG axis: GnRH → LH + FSH              HPG axis: cyclic GnRH → LH surge → ovulation
  LH → Leydig (testosterone)             FSH → follicle growth → estrogen
  FSH → Sertoli (spermatogenesis)        LH surge → ovulation → corpus luteum → progesterone
No natural endpoint                     Menopause: follicle depletion, ~age 50-51
```

---

## Male Anatomy

```
TESTIS:
  Seminiferous tubules — spermatogenesis occurs here
    Sertoli cells (lining): nurse cells, secrete inhibin + ABP (androgen-binding protein)
                            form blood-testis barrier (tight junctions)
    Spermatogenic cells: between and supported by Sertoli cells
    Leydig cells: interstitial, between tubules → testosterone production (LH-stimulated)

  Structure → function:
    Spermatogenic cells divide and differentiate as they move from basement membrane → lumen
    Blood-testis barrier (Sertoli tight junctions): isolates haploid cells from immune system
    (haploid antigens are "self" not trained — could trigger autoimmune attack)

Epididymis: 6-meter coiled tube on posterior testis
  Sperm maturation: ~12 days; acquire motility and fertilizing capability
  Storage: cauda epididymis

Vas deferens → ejaculatory duct (joins seminal vesicle duct) → urethra

ACCESSORY GLANDS:
  Seminal vesicles (60% of ejaculate volume): fructose, prostaglandins, clotting factors
  Prostate gland (20-30%): PSA (prostate-specific antigen), zinc, citric acid, seminalplasmin
  Bulbourethral (Cowper's) glands: pre-ejaculatory mucus, lubrication, pH neutralization
```

---

## Spermatogenesis

```
TIMELINE: ~74 days from stem cell to spermatozoon + 12 days epididymal maturation

SPERMATOGONIA (diploid, 2n) — mitotic self-renewal and commitment
  Type A spermatogonium: self-renews (stem cell reservoir)
  Type B spermatogonium: commits to differentiation
  ↓ Mitosis
PRIMARY SPERMATOCYTE (diploid, 4n after S-phase)
  Undergoes MEIOSIS I (longest phase — stays in prophase I for YEARS in female; in male: ~3 weeks)
  ↓ Meiosis I
SECONDARY SPERMATOCYTES (haploid n, but still 2 chromatids per chromosome)
  ↓ Meiosis II (rapid, ~8 hours)
SPERMATIDS (haploid, n, 23 single-chromatid chromosomes)
  ↓ SPERMIOGENESIS (differentiation — no division)
SPERMATOZOA:
  Acrosome cap (Golgi-derived): contains hyaluronidase + acrosin for zona pellucida penetration
  Head: condensed nucleus
  Midpiece: mitochondria (ATP for flagellar motility)
  Tail (flagellum): 9+2 axoneme (same as cilia); dynein ATPase drives movement
```

### Male Hormonal Axis

```
Hypothalamus: GnRH (pulsatile, every 90 min)
  ↓
Anterior pituitary:
  LH → Leydig cells → TESTOSTERONE
    Testosterone → protein synthesis, muscle, bone, secondary sex characteristics
    Testosterone → DHT (5α-reductase, primarily in prostate + skin)
    DHT: more potent at androgen receptor; drives prostate growth, male pattern baldness
    5α-reductase inhibitors: finasteride (BPH treatment, hair loss prevention)
  FSH → Sertoli cells → spermatogenesis (+ inhibin B production)

NEGATIVE FEEDBACK:
  Testosterone → inhibits GnRH (hypothalamus) + LH (pituitary)
  Inhibin B → inhibits FSH specifically
  High testosterone (exogenous steroids) → ↓ FSH + LH → testicular atrophy + infertility
```

---

## Female Anatomy

```
OVARIES: paired, almond-sized, cortex (follicles) + medulla (vessels/nerves)
  Follicles at all stages of development (or atresia)
  Corpus luteum: post-ovulation structure, progesterone factory

FALLOPIAN TUBES (uterine tubes): 10 cm
  Infundibulum (fimbriae): sweeps oocyte into tube after ovulation
  Ampulla: where fertilization normally occurs
  Isthmus → uterotubal junction
  Ciliated epithelium: beats oocyte/embryo toward uterus (~3-5 days transit)

UTERUS:
  Endometrium: inner layer, cyclically shed (menstruation) or receptive to implantation
    Functional layer: shed each cycle
    Basal layer: regenerates functional layer after menstruation
  Myometrium: thick smooth muscle, contractions for delivery
  Cervix: cylindrical lower segment, opening into vagina (os)
    Produces mucus: thin/watery mid-cycle (sperm-permissive), thick luteal phase (sperm barrier)

VAGINA: fibromuscular tube, Lactobacillus-dominant microbiome, pH ~3.5–4.5
```

---

## Oogenesis: The Fixed Pool Problem

```
Female gametes are NOT continuously produced like sperm:
  ~20 million oogonia in fetal ovary at 5 months gestation
  → 2 million primary oocytes at birth (arrested in PROPHASE I)
  → 400,000 at puberty
  → ~400 actually ovulated in reproductive life
  Remainder undergo ATRESIA (apoptosis) throughout

Arrest in MEIOSIS I PROPHASE:
  Primary oocyte stays here from fetal life until ovulation (up to 50 years!)
  This is why chromosomal nondisjunction (Down syndrome etc.) increases with maternal age:
  cohesins holding chromatids together degrade over decades

LH SURGE → resumes Meiosis I → completes → secondary oocyte + first polar body
FERTILIZATION → resumes Meiosis II → completes → mature ovum + second polar body
(If no fertilization: secondary oocyte disintegrates after ~24 hours)
```

---

## Menstrual Cycle (28 Days)

```
DAY 1: Menstruation begins (progesterone withdrawal → functional endometrium shed)

FOLLICULAR PHASE (Days 1–14):
  FSH ↑ (withdrawal of progesterone/estrogen from previous cycle → FSH released)
  FSH → cohort of primordial follicles recruited
  One becomes dominant follicle (Graafian follicle) — others undergo atresia
  Granulosa cells (FSH-stimulated): aromatize androgens → ESTROGEN ↑
  Theca cells (LH-stimulated): produce androgens (substrate for aromatase)
  Estrogen effects: endometrial proliferation, ↑ LH receptors on granulosa cells,
                   cervical mucus thinning
  Estrogen feedback: initially NEGATIVE on LH/FSH
  At peak estrogen: POSITIVE feedback (estrogen > threshold) → LH SURGE

OVULATION (Day 14):
  LH surge (36–48 hrs duration) → oocyte maturation + follicle rupture
  Prostaglandin-mediated follicle wall breakdown
  Secondary oocyte (in prophase II arrest) released into peritoneal space
  Swept into fallopian tube fimbriae

LUTEAL PHASE (Days 15–28):
  Ruptured follicle → CORPUS LUTEUM (luteinization of granulosa/theca cells)
  Corpus luteum: PROGESTERONE (dominant) + estrogen
  Progesterone effects:
    Endometrial secretory transformation (↑ glands, glycogen, blood vessels = implantation-ready)
    ↓ LH/FSH (negative feedback)
    ↑ Basal body temperature (~0.2–0.5°C — used in fertility awareness)
    Thickens cervical mucus (sperm barrier)

  IF NO IMPLANTATION:
    hCG not produced → corpus luteum lacks support → degenerates (day 23–24)
    Progesterone + estrogen fall → endometrium shed → menstruation

  IF IMPLANTATION:
    Trophoblast → hCG (human chorionic gonadotropin, LH-like) → rescues corpus luteum
    Corpus luteum maintained for ~10 weeks → progesterone maintained → no menstruation
    Placenta takes over progesterone production at ~10–12 weeks
```

---

## Fertilization and Early Development

### Fertilization

```
SPERM CAPACITATION (in female tract):
  ~6–8 hours of exposure to uterine/tubal secretions
  Cholesterol removed from sperm membrane → ↑ membrane fluidity → ↑ Ca²⁺ signaling
  Hyperactivated motility (whip-like)

ZONA PELLUCIDA BINDING:
  Sperm binds ZP3 glycoprotein → triggers ACROSOME REACTION
  Acrosomal enzymes (hyaluronidase, acrosin) released → digest zona pellucida

MEMBRANE FUSION:
  Sperm head fuses with oocyte membrane
  → Ca²⁺ wave in oocyte → cortical granule exocytosis → zona hardening
  ZONA REACTION (block to polyspermy):
    Cortical granules release enzymes → modify ZP3 → no more sperm can bind

SECOND MEIOTIC DIVISION:
  Fertilization stimulus → oocyte completes Meiosis II → mature ovum + 2nd polar body
  Pronuclei form (male + female) → syngamy → zygote (46 chromosomes)
```

### Implantation and Placentation

```
CLEAVAGE (days 1–4): rapid mitosis without growth → morula (16–32 cells)
  → BLASTOCYST (day 4–5):
    Inner cell mass (ICM): embryo proper → ectoderm/mesoderm/endoderm
    Trophoblast: outer layer → placenta
    Blastocoel: fluid-filled cavity

IMPLANTATION (days 6–10, posterior uterine wall typically):
  Trophoblast invades endometrium (decidua)
  Syncytiotrophoblast: invasive, erodes maternal vessels
  Cytotrophoblast: mitotically active precursor

  hCG produced immediately → basis of pregnancy tests (immunoassay for β-hCG)
  β-hCG detectable in blood ~8 days after ovulation, urine ~12 days

PLACENTATION:
  Villous structure: fetal capillaries surrounded by cytotrophoblast + syncytiotrophoblast
  Maternal blood fills intervillous space (hemomonochorial placenta in humans)
  Exchange: O₂, nutrients, IgG, drugs, some viruses (CMV, HIV, Rubella, Zika) cross
  Barriers: Large proteins, RBCs (mostly) don't cross
  Placental functions: gas/nutrient exchange + hormone synthesis (hCG, progesterone, estrogens, hPL)
  hPL (human placental lactogen): antagonizes insulin → maternal glucose spared → gestational DM
```

### Embryonic Development

```
GASTRULATION (week 3): ICM → three germ layers
  Ectoderm → CNS (neural tube), skin, sensory organs, lens, enamel
  Mesoderm → muscle, bone, cartilage, connective tissue, kidney, heart, gonads, blood
  Endoderm → GI epithelium, liver, pancreas, thyroid, lungs, bladder

NEURAL TUBE CLOSURE (weeks 3–4):
  Failure → neural tube defects: anencephaly (cranial) or spina bifida (caudal)
  Folic acid (B9) deficiency major risk factor → recommend 400μg/day pre-conception

ORGANOGENESIS (weeks 3–8): most sensitive period for teratogens
  Heart: tubes fuse + loop (week 3–8)
  Limb buds: appear week 5–8
  Palate closes: weeks 5–12

FETAL PERIOD (week 9 → birth): growth and maturation
  Lung surfactant: adequate by ~34 weeks (earlier with steroid acceleration)
  Brain: neuronal migration weeks 12–20; myelination into postnatal life
```

---

## Contraception

Mechanism classes and failure rates (Pearl index = pregnancies per 100 woman-years of use):

| Class | Examples | Mechanism | Typical use failure rate | Perfect use failure rate |
|-------|----------|-----------|--------------------------|--------------------------|
| Combined hormonal (estrogen + progestin) | OCP, patch, ring | Suppress LH surge (→ no ovulation) + thicken cervical mucus + thin endometrium | ~9% | ~0.3% |
| Progestin-only | Mini-pill, implant (Nexplanon), injectable (DMPA) | Thicken cervical mucus; some suppress ovulation (implant/DMPA reliable; mini-pill variable) | Pills: ~9%; Implant: <0.1% | Implant: <0.1% |
| Intrauterine device (IUD) — copper | Paragard | Cu²⁺ ions toxic to sperm; inhibits fertilization; can be used as emergency contraception up to 5 days | <1% | <1% |
| Intrauterine device (IUD) — levonorgestrel | Mirena, Kyleena | Progestin thickens mucus + endometrial atrophy; minimal systemic absorption | <1% | <1% |
| Barrier | Condom (male/female), diaphragm, cervical cap | Mechanical block to sperm + (condom) STI protection | Condom: ~18%; diaphragm: ~12% | Condom: ~2% |
| Emergency contraception | Plan B (levonorgestrel), ella (ulipristal), Cu-IUD | Delay/inhibit ovulation; does NOT terminate established pregnancy | ~75–95% effective if taken within 72 hrs (Plan B) | — |
| Sterilization | Vasectomy, tubal ligation | Mechanical interruption of vas deferens or fallopian tubes | <0.5% | <0.5% |

**Failure rate hierarchy**: LARC (implant, IUD) >> sterilization >> hormonal pills (with typical adherence) >> barrier

**Mechanism interaction with cycle**: Combined OCP suppresses FSH/LH (no follicle development, no LH surge) — the primary mechanism. Cervical mucus thickening and endometrial atrophy are secondary backup mechanisms that matter if pill-taking is imperfect.

## Parturition (Labor)

```
TRIGGER (multifactorial, not completely understood):
  Fetal cortisol ↑ (lung maturation signal → also signals readiness)
  Estrogen/progesterone ratio shifts (↑ estrogen, ↓ progesterone effect)
  Prostaglandins (PGE₂, PGF₂α) → cervical ripening + uterine contractions
  Stretch receptors in cervix → oxytocin release (Ferguson reflex)

POSITIVE FEEDBACK LOOP:
  Uterine contractions → stretch cervix → hypothalamus → oxytocin ↑
  → more contractions → more stretch → more oxytocin → delivery
  → placenta delivers → stretch stimulus removed → loop breaks

THREE STAGES OF LABOR:
  Stage 1: latent (cervical effacement/dilation 0→10 cm, ~8–12 hrs)
           active (4→10 cm, ~4–6 hrs); transition (8→10 cm)
  Stage 2: fetal expulsion (10 cm to delivery, ~1–2 hrs)
  Stage 3: placental delivery (~5–30 min)

Oxytocin (Pitocin): exogenous used to induce or augment labor
Prostaglandins (misoprostol, dinoprostone): cervical ripening agents
```

---

## Menopause

```
MECHANISM:
  Follicle pool depleted by atresia (~51 years average, range 40–58)
  No follicles → no estrogen/progesterone/inhibin from ovaries
  → FSH + LH surge (no negative feedback) — confirmed by FSH > 30 mIU/mL
  → Permanently elevated FSH/LH

SYMPTOMS:
  Vasomotor: hot flashes (thermoregulatory set point instability)
  Urogenital atrophy: vaginal dryness, dyspareunia, ↑ UTI risk
  Bone: ↓ estrogen → ↑ bone resorption → osteoporosis (50% of trabecular bone lost in first decade)
  Cardiovascular: estrogen cardioprotective (↑ HDL, ↓ LDL, vasodilatory) — lost at menopause
  Mood/sleep disturbances

HORMONE THERAPY:
  Systemic estrogen (+ progestogen in those with uterus): most effective for symptoms
  Benefits: ↓ hot flashes, ↓ bone loss, ↓ CVD risk (< 60 yrs, < 10 yr since menopause)
  Risks: ↑ breast cancer risk (combined E+P), ↑ VTE, ↑ stroke
  Local estrogen (vaginal): for genitourinary symptoms only, minimal systemic absorption

Premature ovarian insufficiency (POI): < 40 yrs; spontaneous or iatrogenic (chemo/radiation)
```

---

## Engineering Bridges

**Oogenesis as pre-allocated fixed resource pool**
All primary oocytes that a woman will ever have are present at birth (~2 million), arrested in prophase I. No new ones are generated postnatally (unlike spermatogenesis). This is a pre-allocated resource pool with no runtime allocation — the pool only depletes, never replenishes. Atresia is the garbage collector running continuously; only ~400 oocytes are ever used. The implication of the long arrest: primary oocytes in a 40-year-old have been paused in meiosis I for four decades, with cohesins (the protein holding chromosome pairs together) slowly degrading — the root cause of age-related aneuploidy.

**Spermatogenesis as continuous production pipeline**
In contrast to oogenesis, spermatogenesis is a continuous assembly line: type A spermatogonia (stem cells) self-renew and feed type B spermatogonia into the differentiation pipeline. The 74-day cycle runs in parallel waves along the seminiferous tubule; at any cross-section, multiple stages of development are occurring simultaneously. This is the biological equivalent of a pipelined processor: no single stage waits idle, throughput is continuous (~1,500 sperm per second per human testis). Temperature sensitivity (scrotal temperature 2–3°C below core) sets the operating range for the enzymes in this pipeline.

**Menstrual cycle as state machine with hormone-driven transitions**
The 28-day cycle can be modeled as a four-state machine:
- **Menstruation**: progesterone/estrogen withdrawal → endometrial shed → FSH rises (entry condition met)
- **Follicular phase**: FSH → follicle growth → estrogen rise → inhibits FSH/LH (negative feedback in force)
- **LH surge / ovulation**: estrogen exceeds threshold → positive feedback → GnRH pulse amplification → LH surge → transition trigger
- **Luteal phase**: corpus luteum → progesterone dominates → suppresses FSH/LH (negative feedback resumes)

Each transition is driven by a hormone crossing a threshold or withdrawing below a threshold — discrete state transitions from continuous signals.

**LH surge as runaway amplification with designed termination**
Below the estrogen threshold (~200 pg/mL for >36 hours), estrogen feeds back negatively on LH release. Above the threshold, the feedback sign inverts: estrogen now stimulates GnRH pulsatility and sensitizes pituitary gonadotrophs. The result is a regenerative (positive feedback) amplification loop: more LH → more follicular estrogen → more LH release. This self-terminates because: (1) the LH surge triggers ovulation, collapsing the Graafian follicle that was producing the estrogen; (2) the corpus luteum that forms secretes progesterone, which suppresses GnRH/LH. This is a controlled runaway process with a built-in termination condition — mechanistically similar to a flip-flop circuit that fires, then resets.

**hCG as keep-alive heartbeat signal**
If implantation occurs, the trophoblast immediately secretes hCG (detectable in blood within 8 days of ovulation). hCG binds the LH/hCG receptor on the corpus luteum and prevents its programmed death at day 23–24. Without hCG, the corpus luteum regresses → progesterone falls → menstruation. hCG is a keep-alive signal that says "implantation happened, maintain the corpus luteum." It has a 24-hour half-life (vs LH's 20-minute half-life) due to heavy glycosylation — it is engineered for sustained receptor occupancy rather than rapid pulsatile signaling.

## Cross-References

- `developmental-biology/01-FERTILIZATION-CLEAVAGE.md` - embryologic start of reproduction.
- `human-biology/05-ENDOCRINE.md` - reproductive hormone axes.
- `disease/09-GENETIC-DEVELOPMENTAL.md` - inherited and developmental disease context.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Spermatogenesis temperature need | Scrotal temperature near 34 C | Cryptorchidism affects fertility and cancer risk. |
| LH surge trigger | Sustained high estrogen switching to positive feedback | Threshold behavior depends on hypothalamic/pituitary readiness. |
| hCG pregnancy role | Corpus-luteum rescue and progesterone maintenance | Placenta later assumes progesterone production. |
| Fertilization egg activation | Calcium wave and cortical-granule exocytosis | Blocks polyspermy and completes meiosis II. |
| Maternal-age aneuploidy risk | Decades-long oocyte arrest and cohesin degradation | Risk rises probabilistically, not deterministically. |
| Progesterone pregnancy maintenance | Uterine quiescence, decidua, immune tolerance | Parturition involves functional progesterone withdrawal. |

---

## Common Confusion Points

**Spermatogenesis vs spermiogenesis**
Spermatogenesis = entire process (spermatogonia → spermatozoa). Spermiogenesis = last step only: spermatid differentiation into spermatozoon (no cell division — just morphological remodeling: acrosome, flagellum, nucleus compaction).

**Corpus luteum vs corpus albicans**
Corpus luteum = active post-ovulation progesterone factory (13–14 days if no pregnancy, then degenerates). Corpus albicans = the scar tissue remnant after corpus luteum regression. Multiple corpora albicantia = record of past ovulations.

**hCG vs LH: similar but different**
Both LH and hCG bind the same receptor (LH/hCG receptor on Leydig cells and granulosa/luteal cells). That's why hCG rescues the corpus luteum. hCG has a longer half-life (t½ ~24 hrs vs LH ~20 min) due to extensive glycosylation → more prolonged stimulation.

**When does placenta take over progesterone?**
"Luteo-placental shift": around weeks 8–10. Before that, corpus luteum is essential for progesterone. Surgical removal of corpus luteum before 8 weeks → miscarriage. After 10 weeks, placenta is self-sufficient.

**Estrogen in menopause: not zero**
Adrenal androgens (DHEA, androstenedione) are still produced → converted to estrone (E1) by aromatase in adipose tissue. Obese postmenopausal women have higher estrogen → ↑ endometrial cancer risk. This is why obesity ↑ endometrial cancer.
