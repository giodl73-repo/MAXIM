---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 10-CHEMISTRY.md or promote .proof/backfill/sources/spices/proof-source/10-CHEMISTRY.source.md after review"
proof_original: "10-CHEMISTRY.md"
proof_repair_command: "proof backfill 10-CHEMISTRY.md --output-source .proof/backfill/sources/spices/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:spices:chemistry
kind: guide
module: spices
section: spices
title: Spice Chemistry - Alkaloids, Phenylpropanoids, Terpenes
status: source-custody
source_custody: partial
current_path: spices/10-CHEMISTRY.md
canonical_path: spices/10-CHEMISTRY.md
backsource_ids: [proof-backfill:spices:10-chemistry, git-history:spices:10-chemistry]
concepts: [chemistry]
root_concepts: [chemistry]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Spice Chemistry — Alkaloids, Phenylpropanoids, Terpenes

## The Big Picture

Capsaicin produces a burning sensation by activating sensory neurons through a receptor that also responds to noxious heat [@spices-source-10].

```
+------------------------------------------------------------------+
|              WHY PLANTS MAKE THESE COMPOUNDS                     |
|                                                                  |
|  ALL SPICE COMPOUNDS = SECONDARY METABOLITES                     |
|  (not primary metabolism: not protein/carbohydrate/DNA)          |
|                                                                  |
|  PRIMARY FUNCTIONS (evolutionary):                               |
|  .-----------------.  .-----------------.  .-----------------.   |
|  | HERBIVORE       |  | PATHOGEN        |  | SEED DISPERSAL  |   |
|  | DETERRENCE      |  | RESISTANCE      |  | MANAGEMENT      |   |
|  | Bitter alkaloids|  | Thymol/carvacrol|  | Capsaicin deters|   |
|  | burn with capsai|  | antimicrobial   |  | mammals, not    |   |
|  | cin - mammals   |  | Allicin vs      |  | birds           |   |
|  | avoid           |  | pathogens       |  |                 |   |
|  .-----------------.  .-----------------.  .-----------------.   |
|                                                                  |
|  THREE MAJOR BIOSYNTHETIC PATHWAYS:                              |
|  Phenylpropanoid pathway -> cinnamaldehyde, eugenol, anethole,   |
|                            capsaicin backbone, curcumin          |
|  Terpenoid pathway (MVA/MEP) -> terpenes, monoterpenes, steroids |
|  Alkaloid biosynthesis (varied) -> piperine, capsaicin amide     |
+------------------------------------------------------------------+
```

---

## The Three Main Chemical Classes

### Class 1: Pungency Compounds (Heat/Burn)

These compounds activate pain receptors, not taste receptors:

```
CAPSAICIN FAMILY (Capsaicinoids):
  Structural class: Vanillylamide alkaloids
  Key compound: 8-methyl-N-vanillyl-6-nonenamide (capsaicin)
  Receptor: TRPV1 (Transient Receptor Potential Vanilloid 1)
  Binding site: Tyr511 + Ser512 in transmembrane domain

  BIOSYNTHESIS:
  Phenylalanine -> 4-coumaric acid -> ferulic acid -> vanillylamine
                                                    (aromatic head)
        +
  Leucine/valine -> branched fatty acid (acyl tail)
  Capsaicin synthase (FATB-related acyl transferase) joins them
  Produced: only in placenta (white ribs) of Capsicum fruit

  POTENCY SERIES (TRPV1 binding affinity):
  Resiniferatoxin (from Euphorbia, 500-1000x capsaicin) >
  Capsaicin > Dihydrocapsaicin ≈ Nordihydrocapsaicin > Homodihydrocapsaicin

+-----------------------------------------------------------+
| PUNGENCY COMPOUND      | RECEPTOR | SPICE SOURCE          |
+-----------------------------------------------------------+
| Capsaicin              | TRPV1    | Capsicum peppers      |
| Dihydrocapsaicin       | TRPV1    | Capsicum peppers      |
| 6-Gingerol             | TRPV1    | Fresh ginger          |
| 6-Shogaol              | TRPV1    | Dried ginger (2x gin) |
| Piperine               | TRPA1/V1 | Black pepper          |
| Allyl isothiocyanate   | TRPA1    | Mustard/wasabi/horse. |
| Cinnamaldehyde         | TRPA1    | Cinnamon              |
| Hydroxy-alpha-sanshool | TRPV1/A1 | Sichuan pepper        |
+-----------------------------------------------------------+

KEY DISTINCTION:
  TRPV1 (capsaicin/ginger): burning heat, lingers, fat-soluble
  TRPA1 (mustard/horseradish): acute nasal sting, water-soluble,
    volatile (clears quickly) - explains sinus-clearing mustard burn
  Sichuan pepper (hydroxy-alpha-sanshool): tingling/numbness on BOTH
    -> explains the unique "electric" numbing sensation
```

---

### Class 2: Phenylpropanoid Pathway

The dominant biosynthetic route for most spice aromatic compounds:

```
PHENYLPROPANOID PATHWAY:

L-Phenylalanine (amino acid)
       |
       | PAL (phenylalanine ammonia-lyase) - key entry enzyme
       v
trans-Cinnamic acid
       |
       | C4H (cinnamate 4-hydroxylase, cytochrome P450)
       v
p-Coumaric acid (4-coumaric acid)
       |
       +---> Flavonoids (anthocyanins, quercetin, etc.)
       |
       | CoA ligase
       v
p-Coumaroyl-CoA
       |
       +---> Lignin monomers (structural compounds)
       |
       | COMT (caffeic acid O-methyltransferase)
       v
Ferulic acid
       |
       +---> EUGENOL (cloves, bay, basil, cinnamon)
       |    via eugenol synthase
       |
       +---> CINNAMATES (cinnamon)
       |    via COMT + reductase -> cinnamaldehyde
       |
       +---> ANETHOLE (fennel, anise, star anise)
       |    via propenylphenol reductase pathway
       |
       +---> SAFROLE (sassafras) -> controlled substance precursor
       |
       +---> CAPSAICIN BACKBONE (vanillylamine portion)
       |
       +---> CURCUMIN (via curcumin synthase in Curcuma)

THE KEY INSIGHT:
  Cinnamaldehyde, eugenol, anethole, capsaicin backbone, curcumin
  ALL originate from the SAME amino acid via the SAME pathway
  This explains chemical kinship across apparently unrelated spices
```

---

### Class 3: Terpenoid Pathway

Terpenes are the largest class of natural products (~50,000 known):

```
TERPENOID BIOSYNTHESIS:
  Built from 5-carbon isoprene (C5) units
  Two parallel pathways:
  MVA (mevalonate) pathway: cytoplasm -> sesquiterpenes, sterols
  MEP (methylerythritol phosphate) pathway: plastid -> monoterpenes, diterpenes

  C₅  = Isoprene (hemiterpene, reactive monomer)
  C₁₀ = Monoterpenes (GPP precursor)
  C₁₅ = Sesquiterpenes (FPP precursor)
  C₂₀ = Diterpenes (GGPP precursor)

MONOTERPENES (C₁₀) - THE MAIN SPICE AROMA CLASS:
+------------------+------------------+--------------------+
| COMPOUND         | SPICE SOURCES    | CHARACTER          |
+------------------+------------------+--------------------+
| 1,8-Cineole      | Cardamom,        | Eucalyptus, cool,  |
| (Eucalyptol)     | rosemary, bay    | camphorous         |
+------------------+------------------+--------------------+
| Linalool         | Coriander seed,  | Floral, lavender,  |
|                  | cardamom, basil  | slightly citrus    |
+------------------+------------------+--------------------+
| Limonene         | Cumin, dill,     | Citrus (orange if  |
|                  | caraway, lemon   | R-; turpentine S-) |
+------------------+------------------+--------------------+
| α-Pinene         | Rosemary,        | Pine, resinous,    |
|                  | juniper, nutmeg  | clean              |
+------------------+------------------+--------------------+
| Thymol           | Thyme, oregano   | Medicinal, pungent,|
| (monoterpene     |                  | antiseptic         |
| phenol)          |                  |                    |
+------------------+------------------+--------------------+
| Carvacrol        | Oregano, thyme   | Similar to thymol, |
|                  |                  | more spicy-warm    |
+------------------+------------------+--------------------+
| Camphor          | Rosemary, sage,  | Medicinal,         |
|                  | black cardamom   | penetrating        |
+------------------+------------------+--------------------+
| R-Carvone        | Caraway, dill    | Rye bread, caraway |
| S-Carvone        | Spearmint        | Spearmint (SAME MW)|
+------------------+------------------+--------------------+

SESQUITERPENES (C₁₅):
  Zingiberene -> ginger (earthy, woody back-note)
  β-Caryophyllene -> cloves, black pepper (woody, slight pepper)
    ALSO: a CB2 receptor agonist (endocannabinoid pathway)
    -> makes β-caryophyllene technically a dietary cannabinoid
  Bisabolene -> ginger, cumin (woody, balsamic)
```

---

## Chirality and Olfaction

The carvone example is the clearest illustration, but the principle is general:

```
OLFACTORY CHIRALITY:

RULE: Olfactory receptors are proteins -> inherently chiral
      Two enantiomers can smell different, similar, or one may
      have no smell at all

STRIKING EXAMPLES:
  R-Carvone: caraway / dill character
  S-Carvone: spearmint character
  Same molecular formula: C₁₀H₁₄O
  Same MW: 150.22 g/mol
  Different smell: as different as rye bread vs toothpaste

  R-Limonene: orange-citrus
  S-Limonene: turpentine-like
  One smells like fruit; the other is offensive

  R-Muscone (from musk deer): classic musk fragrance
  S-Muscone: less powerful, different character

WHY THIS HAPPENS:
  Olfactory receptors (OR gene family, ~400 functional in humans):
  Transmembrane G-protein coupled receptors (GPCRs)
  Binding pocket = asymmetric (made of L-amino acids, all chiral)
  Enantiomers fit differently -> different activation profile
  -> Different signal -> different perceived odor

  This is why:
  Natural plant enantiomer ratios matter
  Synthetic compounds often = racemic mixtures
  Artificial carvone = mix of both -> different smell than natural
  Premium flavor/fragrance industry specifies enantiopure compounds
```

---

## Alkaloids in Spices

```
ALKALOIDS = Nitrogen-containing secondary metabolites
            Generally bitter-tasting; often physiologically active

SPICE ALKALOIDS:
  Piperine (piperidine alkaloid):
    Pepper -> primarily TRPA1/V1 agonist
    CYP3A4 + P-glycoprotein inhibitor -> bioavailability enhancer
    + P-gp inhibition -> clinically significant drug interactions

  Capsaicin (vanillylamide - technically a capsaicinoid):
    Not classic alkaloid definition but nitrogen-containing
    TRPV1 agonist -> described above

  Theobromine + Caffeine (methylxanthines):
    Cacao / coffee / tea - related to spice trade historically
    Adenosine receptor antagonists -> stimulant effects
    Theobromine: less CNS-stimulating, more cardiac/diuretic

  Myristicin (not strictly alkaloid, but psychoactive):
    Nutmeg -> metabolized to MMDA (amphetamine-like)
    Not nitrogen-containing (phenylpropanoid) but physiologically significant

  Safrole:
    Found in sassafras + trace in nutmeg/black pepper
    Carcinogen (converted to 1'-hydroxysafrole, DNA adduct-forming)
    Banned as food additive in US (1960)
    Safrole also a scheduled precursor (MDMA synthesis route) -> DEA Schedule I precursor
```

---

## Flavor Perception Architecture

```
WHAT "FLAVOR" ACTUALLY IS:

  RETRONASAL OLFACTION (dominant, ~80% of what we call "flavor"):
    Volatile compounds rise from throat -> nasal cavity during eating
    Detected by ~400 olfactory receptor types
    Brain integrates with taste -> "flavor" experience

  TASTE (gustatory, ~20%):
    Tongue taste buds: sweet, salty, bitter, sour, umami, (fat/kokumi)
    Only detects non-volatile or slightly volatile compounds in solution

  TRIGEMINAL (chemesthesis - the "pain" component):
    CN V (trigeminal nerve) innervates mouth/nose
    Capsaicin/piperine/allyl ITC bind channels -> heat/sting/burn
    Sichuan pepper (sanshool) -> tingling/buzzing/electric sensation
    Menthol -> cooling via TRPM8 activation
    Not taste; not smell; a separate somatosensory modality

FULL FLAVOR EQUATION:
  Flavor = Retronasal olfaction + Taste + Trigeminal + Texture + Temperature + Expectations
```

---

## Industrial Extraction Methods

```
ESSENTIAL OIL PRODUCTION:

STEAM DISTILLATION (most common):
  Steam passed through plant material
  Volatile compounds carried with steam -> condense -> separate from water
  Cannot capture: non-volatile flavor compounds, heat-sensitive compounds
  Result: essential oil = primarily volatile monoterpenes/sesquiterpenes

COLD PRESSING (citrus only):
  Mechanical rupture of oil glands in citrus peel
  No heat -> preserves full volatile profile
  Limited to: orange, lemon, lime, bergamot essential oils

SOLVENT EXTRACTION -> CONCRETE -> ABSOLUTE:
  Hexane/ethanol extraction of plant material
  Removes: everything soluble including waxes, chlorophylls
  Concentration -> concrete (waxy, solid)
  Alcohol washing -> absolute (higher purity aromatic compounds)
  More complete profile than steam distillation; solvent residue concern

SUPERCRITICAL CO₂ EXTRACTION:
  CO₂ at >31.1 deg C, >73.8 bar = supercritical fluid (liquid-like density,
    gas-like diffusion) -> excellent solvent
  Tunable: adjust pressure/temperature -> select compound class
  No solvent residue; mild conditions -> heat-sensitive compounds preserved
  Best quality for comparison; more expensive
  Example: supercritical CO₂ hops extract for dry-hopping beer

OLEORESIN:
  Solvent extraction capturing volatile + non-volatile compounds
  Higher flavor completeness than essential oil
  Used in food industry (paprika oleoresin = red color + flavor)
```

---

## Synergy and Interaction

```
COMPOUND INTERACTIONS:

CAPSAICIN + FAT RELIEF:
  Capsaicin = hydrophobic -> doesn't dissolve in water
  Water disperses capsaicin droplets -> SPREADS the burn
  Fat/oil: dissolves capsaicin -> removes from receptor sites
  Casein (milk protein): amphiphilic micelles bind capsaicin
  BEST: whole milk > skim milk ≈ beer >>> water for burn relief

TERPENE ENTOURAGE:
  Full essential oil ≠ sum of individual compounds
  Combinations can be synergistic (more than additive)
  or antagonistic (less than additive)
  Example: thymol antibacterial activity enhanced by p-cymene
  (p-cymene alone: weak; thymol alone: moderate; together: 25x synergy)
  Reason: p-cymene disrupts membrane permeability -> thymol enters better

PIPERINE BIOAVAILABILITY ENHANCEMENT:
  Piperine inhibits: CYP3A4 (liver phase I metabolism)
                    P-glycoprotein (efflux pump in gut)
  Both mechanisms INCREASE absorption of co-administered compounds
  Curcumin: 20x bioavailability
  Numerous drugs: significant interaction (phenytoin, propranolol)
  This is a real drug interaction, not trivial

MENTHOL COOLING + CAPSAICIN HEAT:
  TRPM8 (menthol/cold receptor) + TRPV1 (heat/capsaicin)
  Simultaneous activation: complex mixed perception
  Icy Hot / Bengay: deliberately uses this paradox
  Tiger Balm: menthol + camphor + clove oil = multiple channel stimulation
```

---

## Decision Cheat Sheet

| Question | Answer |
|----------|--------|
| What's the master biosynthetic pathway for spice aromatics? | Phenylpropanoid pathway: phenylalanine → cinnamic acid → multiple branches → eugenol, cinnamaldehyde, anethole, curcumin, capsaicin backbone |
| What receptor does capsaicin bind? | TRPV1 — thermosensor (fires >43°C); capsaicin opens it at room temp. Discovered David Julius, Nobel 2021. |
| What receptor does mustard/wasabi/horseradish bind? | TRPA1 — explains the different quality of burn (acute nasal/sinus hit vs lingering mouth burn of capsaicin) |
| Why do carvone enantiomers smell different? | Olfactory receptors (GPCRs) are made of chiral amino acids → inherently chiral binding pockets → distinguish mirror images |
| What makes β-caryophyllene special? | CB2 receptor agonist — a dietary cannabinoid. Found in cloves, black pepper, rosemary. No psychoactivity (CB2 is peripheral, not CNS). |
| Why does fat relieve capsaicin burn but water doesn't? | Capsaicin is hydrophobic — water disperses it; fat/casein dissolves and removes it from receptor sites |
| What are the three channels of flavor perception? | Retronasal olfaction (~80%), taste (tongue, ~20%), trigeminal/chemesthesis (heat/sting/tingle) |
| Why is safrole regulated? | Carcinogen (1'-hydroxysafrole forms DNA adducts) AND DEA Schedule I precursor for MDMA synthesis |

---

## Common Confusion Points

**"Essential oil" doesn't mean "most important oil":** "Essential" = "pertaining to essence" (i.e., the aromatic essence of the plant). Steam distillate of volatile compounds. Contains primarily terpenes; incomplete representation of full flavor profile. Oleoresin or CO₂ extract is more complete.

**TRPV1 and TRPA1 are different channels with different pharmacology:** Capsaicin antagonists block TRPV1 but not TRPA1. Mustard gas (allyl ITC) targets TRPA1. Menthol targets TRPM8. These are clinically distinct targets — explaining why different "hot" sensations have different qualities.

**Piperine's drug interaction isn't trivial:** At doses people take curcumin/bioperine supplements (~5–20mg), CYP3A4 inhibition is clinically significant. Many drugs are CYP3A4 substrates (statins, cyclosporine, HIV protease inhibitors, warfarin). Piperine + any of these = potentially major interaction.

**Alkaloids aren't all the same:** Piperine (mildly bioactive), myristicin (psychoactive via MMDA metabolism), safrole (carcinogen), theobromine (mild stimulant), caffeine (strong stimulant) — all "alkaloids" — but pharmacologically unrelated. The category "alkaloid" = structural chemistry (nitrogen-containing), not pharmacological class.
