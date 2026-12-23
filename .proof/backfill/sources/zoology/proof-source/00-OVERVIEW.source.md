---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/zoology/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/zoology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:zoology:overview
kind: guide
module: zoology
section: zoology
title: Zoology - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: zoology/00-OVERVIEW.md
canonical_path: zoology/00-OVERVIEW.md
backsource_ids: [proof-backfill:zoology:00-overview, git-history:zoology:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Zoology — Landscape and Taxonomy

## The Big Picture

Animals are multicellular eukaryotes that obtain nutrients from other organisms or organic material [@zoology-source-00].

Zoology is the study of animals — one of two major eukaryotic kingdoms alongside plants (plus fungi, protists, bacteria). Animals are heterotrophs with ingestive nutrition, typically motile, lacking cell walls, and undergoing sexual reproduction. The ~1.5 million described animal species span ~30 phyla and represent the most morphologically diverse domain of eukaryotic life.

```
ANIMAL KINGDOM IN THE TREE OF LIFE
=====================================

EUKARYOTA
|
+-- PLANTAE (photosynthetic; cell walls)
+-- FUNGI (absorptive; cell walls; chitin)
+-- PROTISTA (paraphyletic; diverse)
+-- ANIMALIA (~1.5 million described spp)
    |
    +-- PARAZOA (no true tissues)
    |   +-- Porifera (sponges: ~10,000 spp)
    |   +-- Placozoa (~3 spp; simplest animals)
    |
    +-- EUMETAZOA (true tissues)
        |
        +-- RADIATA (radial symmetry)
        |   +-- Cnidaria (jellyfish, corals: ~10,000 spp)
        |   +-- Ctenophora (comb jellies: ~100 spp)
        |
        +-- BILATERIA (bilateral symmetry; ~99% of animals)
            |
            +-- PROTOSTOMIA
            |   +-- Lophotrochozoa
            |   |   +-- Mollusca (~100,000 spp)
            |   |   +-- Annelida (~22,000 spp)
            |   |   +-- Platyhelminthes (~20,000 spp)
            |   |   +-- Brachiopoda, Bryozoa, Phoronida
            |   |
            |   +-- Ecdysozoa
            |       +-- Arthropoda (~1,000,000 spp) <- LARGEST PHYLUM
            |       +-- Nematoda (~25,000 spp described; ~1M estimated)
            |       +-- Tardigrada, Priapulida, others
            |
            +-- DEUTEROSTOMIA
                +-- Echinodermata (~7,000 spp)
                +-- Hemichordata (~120 spp)
                +-- CHORDATA (~65,000 spp)
                    +-- Urochordata (tunicates)
                    +-- Cephalochordata (lancelets)
                    +-- VERTEBRATA (~58,000 spp)
```

---

## What Defines an Animal

```
ANIMAL DIAGNOSTIC CHARACTER SUITE
===================================

REQUIRED:
  1. Eukaryotic (membrane-bound nuclei)
  2. Multicellular (no single-celled animals)
  3. Heterotrophic (cannot fix own carbon; must ingest)
  4. No cell walls (vs plants + fungi)
  5. Most: motile at some life stage
  6. Most: sexual reproduction (haploid gametes fusing -> diploid)
  7. Most: embryonic development through blastula stage

DERIVED CHARACTERS (not universal):
  Nervous system (absent in Porifera, Placozoa)
  Muscles (absent in Porifera)
  Bilateral symmetry (absent in Porifera, Cnidaria, many Echinodermata)
  Coelom (absent or modified in many)
  Segmentation (present in Annelida, Arthropoda, Chordata; convergent)
```

---

## The Phylum-Level Summary

```
MAJOR ANIMAL PHYLA
====================

INVERTEBRATES (~95% of all animal species):
+-------------------+----------+----------------------------+
| Phylum            | Spp      | Representatives            |
+-------------------+----------+----------------------------+
| Arthropoda        | ~1,000K  | Insects, crustaceans,      |
|                   |          | spiders, mites             |
| Nematoda          | ~25K desc | Roundworms, C. elegans     |
|                   | (~1M est)|                            |
| Mollusca          | ~100K    | Snails, clams, octopus     |
| Platyhelminthes   | ~20K     | Tapeworms, flukes,         |
|                   |          | planarians                 |
| Annelida          | ~22K     | Earthworms, leeches,       |
|                   |          | polychaetes                |
| Cnidaria          | ~10K     | Jellyfish, corals, anemones|
| Echinodermata     | ~7K      | Starfish, sea urchins,     |
|                   |          | sea cucumbers              |
| Porifera          | ~10K     | Sponges                    |
+-------------------+----------+----------------------------+

VERTEBRATES:
+-------------------+----------+----------------------------+
| Group             | Spp      | Representatives            |
+-------------------+----------+----------------------------+
| Fish (all)        | ~35K     | Sharks, bony fish          |
| Birds             | ~10.6K   | See ornithology/           |
| Reptiles          | ~11K     | Lizards, snakes, turtles,  |
|                   |          | crocodilians               |
| Mammals           | ~5.6K    | All mammal orders          |
| Amphibians        | ~8.5K    | Frogs, salamanders,        |
|                   |          | caecilians                 |
+-------------------+----------+----------------------------+
```

---

## Major Subfield Map

```
ZOOLOGY SUBDISCIPLINES
========================
+-------------------+------------------------------------------+
| Comparative morph | Body plans, symmetry, organ homology     |
| Physiology        | Organ systems, homeostasis               |
| Developmental bio | Embryology, evo-devo, Hox genes          |
| Ethology          | Behavior: mechanisms + function          |
| Behavioral ecol.  | Foraging, mating, altruism               |
| Ecology           | Populations, communities, ecosystems     |
| Systematics       | Taxonomy, phylogenetics                  |
| Evolutionary bio  | Speciation, adaptation, macroevolution   |
| Parasitology      | Host-parasite interactions               |
| Conservation      | Species + habitat protection             |
+-------------------+------------------------------------------+
```

---

## Protostome vs Deuterostome Development

```
PROTOSTOME vs DEUTEROSTOME
=============================

PROTOSTOME ("mouth first"):
  Blastopore -> mouth
  Spiral, determinate cleavage
  Schizocoelomate (coelom from solid mesoderm splitting)
  Groups: Arthropoda, Mollusca, Annelida, Nematoda, Platyhelminthes

DEUTEROSTOME ("mouth second"):
  Blastopore -> anus; mouth forms secondarily
  Radial, indeterminate cleavage
  Enterocoelous (coelom from gut outpocketings)
  Groups: Echinodermata, Chordata

DEVELOPMENTAL FATE:
  Protostome determinate cleavage:
    Each blastomere fate fixed early
    Remove one cell -> defect (mosaic development)
  Deuterostome indeterminate cleavage:
    Fate not fixed at first divisions
    Separate identical twins are possible
    Remove one cell at 2-cell stage -> two complete embryos
    (basis for natural twinning in mammals)
```

---

## Vertebrate Overview

```
VERTEBRATE DIVERSITY
=====================

SUPERCLASS PISCES (fish; paraphyletic):
  Agnatha (jawless): lampreys, hagfish (~120 spp)
  Chondrichthyes: cartilaginous fish (~1,100 spp)
    Sharks, rays, skates, chimaeras
  Osteichthyes (bony fish):
    Actinopterygii (ray-finned): ~33,000 spp (largest vertebrate class)
    Sarcopterygii (lobe-finned): ~8 species (coelacanths + lungfish)
      + all tetrapods evolved from this group

TETRAPODA (4-limbed descendants of Sarcopterygii):
  Amphibia: ~8,500 spp; aquatic larvae; terrestrial adults
  Reptilia (including birds):
    Lepidosauria (lizards, snakes, tuatara): ~10,000 spp
    Archosauria (birds + crocodilians): ~10,600 bird spp + 27 croc spp
    Testudines (turtles): ~360 spp
  Mammalia: ~5,600 spp
    Monotremata (egg-laying): platypus + echidnas (5 spp)
    Marsupialia (pouched): ~330 spp
    Placentalia: ~5,200 spp (orders: Rodentia, Chiroptera, Primates...)
```

---

## How This Library Is Organized

```
00-OVERVIEW.md                <- this file: landscape + taxonomy
01-ANIMAL-DIVERSITY.md        <- phyla, body plan diversity
02-BODY-PLANS.md              <- symmetry, segmentation, coelom
03-COMPARATIVE-PHYSIOLOGY.md  <- organ systems across phyla
04-ETHOLOGY.md                <- Tinbergen's 4 questions
05-BEHAVIORAL-ECOLOGY.md      <- foraging, mating, altruism
06-CONVERGENT-EVOLUTION.md    <- Conway Morris vs Gould
07-DEVELOPMENT.md             <- embryology, Hox genes, evo-devo
08-ECOLOGY-NICHES.md          <- niches, trophic roles, community
09-CONSERVATION-ZOOLOGY.md    <- defaunation, megafauna, recovery
```

---

## Decision Cheat Sheet

| Question | Answer |
|----------|--------|
| Largest animal phylum by species? | Arthropoda (~1 million spp) |
| Most species-rich vertebrate class? | Actinopterygii (ray-finned fish, ~33,000 spp) |
| What is the protostome/deuterostome split? | Blastopore fate: mouth (proto) vs anus (deutero) |
| What defines Bilateria? | Bilateral symmetry; three germ layers; most animals |
| Are fish monophyletic? | No -- "fish" is paraphyletic (tetrapods evolved from fish) |
| What are Lophotrochozoa? | Major protostome clade: molluscs, annelids, flatworms |
| What are Ecdysozoa? | Major protostome clade: arthropods, nematodes (molt to grow) |

---

## Common Confusion Points

**Fish is paraphyletic**: A clade called "fish" including all fish but excluding tetrapods doesn't exist monophyletically. Coelacanths and lungfish are more closely related to tetrapods than to sharks. "Fish" is a grade, not a clade.

**Reptiles is also paraphyletic in traditional use**: Classic Reptilia excluded birds. Modern Reptilia = Amniota minus Mammalia (still paraphyletic) OR = Sauropsida including birds (monophyletic). The inclusion of birds in Reptilia is the phylogenetically correct modern treatment.

**Invertebrate is a negative definition**: "Invertebrate" = animal without a vertebral column. This includes 95%+ of animal species and multiple unrelated lineages. Not a natural group — just a convenient term for "not a vertebrate."

**Nematodes are massively undescribed**: ~25,000 species described but estimated >1 million exist. A teaspoon of good agricultural soil contains ~1 million nematodes. The most abundant animal on Earth by individual count is probably a nematode, not an insect.

**Sponges are animals**: Porifera (sponges) lack true tissues and muscles, have no nervous system, and are sessile as adults. Yet they are animals — multicellular, heterotrophic, no cell walls, with a blastula stage in development. They represent the most divergent animal body plan.

See also [Fish Otoliths and Age Interpretation](10-FISH-OTOLITHS-AND-AGE-INTERPRETATION.md).

See also [Bird Molt and Plumage Sequence](BIRD-MOLT-AND-PLUMAGE-SEQUENCE.md).

See also [Mammalian Dentition and Diet](MAMMALIAN-DENTITION-AND-DIET.md).

See also [Sampling animal behavior](SAMPLING-ANIMAL-BEHAVIOR.md).

## Mammalian development and anatomy

- [The tail membrane in bats](THE-TAIL-MEMBRANE-IN-BATS.md)
