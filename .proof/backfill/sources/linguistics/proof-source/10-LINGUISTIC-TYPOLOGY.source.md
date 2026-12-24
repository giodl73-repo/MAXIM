---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 10-LINGUISTIC-TYPOLOGY.md or promote .proof/backfill/sources/linguistics/proof-source/10-LINGUISTIC-TYPOLOGY.source.md after review"
proof_original: "10-LINGUISTIC-TYPOLOGY.md"
proof_repair_command: "proof backfill 10-LINGUISTIC-TYPOLOGY.md --output-source .proof/backfill/sources/linguistics/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:linguistics:linguistic-typology
kind: guide
module: linguistics
section: linguistics
title: "Linguistic Typology"
status: in-review
source_custody: partial
current_path: linguistics/10-LINGUISTIC-TYPOLOGY.md
canonical_path: linguistics/10-LINGUISTIC-TYPOLOGY.md
backsource_ids: [proof-backfill:linguistics:10-linguistic-typology, git-history:linguistics:10-linguistic-typology]
concepts: [linguistic, typology]
root_concepts: [linguistic, typology]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 10 — Linguistic Typology

## The Big Picture

```
Question -> define feature -> code languages -> examine sample -> claim
                                                    |
                                             family and region
```

Linguistic typology compares structural features across languages. Use [Syntax](03-SYNTAX.md) for clause structure and the [World Languages overview](../world-languages/00-OVERVIEW.md) for language-specific starting points.

## Code order and alignment separately

WALS classifies the dominant order of subject, object, and verb and allows for languages without a clear dominant order. Dominance concerns the comparable clauses examined. A language can permit other orders. [@maximWalsOrder] [@maximWalsDominance]

For case alignment, **S** is the sole argument of an intransitive clause, **A** the more agent-like argument of an ordinary transitive clause, and **P** its more patient-like argument. Nominative–accusative case marking groups S with A. Ergative–absolutive groups S with P. Code full nouns, pronouns, and verbal marking in their respective domains. [@maximWalsAlignment]

## Worked sample — Which claim survives?

This sample is fictional. Every row has enough documentation to code the two features.

| Language | Family | Region | Dominant order | Full noun-case alignment |
| --- | --- | --- | --- | --- |
| A | X | North | SOV | Nominative–accusative |
| B | X | North | SOV | Nominative–accusative |
| C | X | North | SOV | Nominative–accusative |
| D | Y | South | SVO | Nominative–accusative |
| E | Z | East | SOV | Ergative–absolutive |

Four of five rows have SOV order. Keeping one language per family gives two SOV languages out of three. D refutes a claim that every language in the sample uses SOV. E refutes a claim that SOV entails nominative–accusative alignment. Neither counting rule provides a global estimate from such a small and concentrated sample. WALS explains how its core samples sought both genealogical and geographic diversity. [@maximWalsSampling]

## Common Confusion Points

**More rows can mean more relatives.** Compare counts with the representation of families and regions. Language contact can also produce similarities between unrelated neighboring languages. [@maximWalsSampling]

## Decision Cheat Sheet

| Claim | First check |
| --- | --- |
| An order is dominant | Comparable clauses and the criterion for dominance |
| A language has a given alignment | Treatment of S, A, and P in the stated domain |
| A pattern is frequent | Denominator, missing observations, family, and region |
| A pattern is universal | Counterexamples under the same coding |

See also [Evidentiality and Information Source](13-EVIDENTIALITY-INFORMATION-SOURCE.md).

See also [Switch-Reference in Clause Chains](15-SWITCH-REFERENCE-CLAUSE-CHAINS.md).

See also [Differential Object Marking](17-DIFFERENTIAL-OBJECT-MARKING.md).

See also [Nominal Classifiers and Agreement](NOMINAL-CLASSIFIERS-AND-AGREEMENT.md).

See also [Relativization and the Accessibility Hierarchy](RELATIVIZATION-AND-THE-ACCESSIBILITY-HIERARCHY.md).

See also [Inclusive and Exclusive Pronouns](INCLUSIVE-AND-EXCLUSIVE-PRONOUNS.md).

## Related Entry

- [Numeral Systems in Languages](NUMERAL-SYSTEMS-IN-LANGUAGES.md)
