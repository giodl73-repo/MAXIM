---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 44-DEFEASIBLE-REASONING.md or promote .proof/backfill/sources/philosophy/proof-source/44-DEFEASIBLE-REASONING.source.md after review"
proof_original: "44-DEFEASIBLE-REASONING.md"
proof_repair_command: "proof backfill 44-DEFEASIBLE-REASONING.md --output-source .proof/backfill/sources/philosophy/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:philosophy:defeasible-reasoning
kind: guide
module: philosophy
section: philosophy
title: "Defeasible Reasoning and Exceptions"
status: in-review
source_custody: partial
current_path: philosophy/44-DEFEASIBLE-REASONING.md
canonical_path: philosophy/44-DEFEASIBLE-REASONING.md
backsource_ids: [proof-backfill:philosophy:44-defeasible-reasoning, git-history:philosophy:44-defeasible-reasoning]
concepts: [defeasible, reasoning]
root_concepts: [defeasible, reasoning]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 44 — Defeasible Reasoning and Exceptions

A defeasible inference is reasonable given the information available and can be withdrawn when relevant information arrives. Knowing that an animal is a bird supports an ordinary expectation that it flies. Finding out that it is a penguin blocks that inference. The original classification of the animal as a bird still stands. [@r35Nonmonotonic]

## Following the change

| Information available | Inference about flight |
| --- | --- |
| The animal is a bird | Infer flight provisionally under a normal-case default |
| The animal is a bird and a penguin | Withdraw the flight inference and apply what is known about penguins |

A logic is monotonic if adding premises preserves every conclusion already derivable. Defeasible reasoning motivates **nonmonotonic** systems, whose conclusions can shrink as more premises are added. This provides one way to model ordinary reasoning with incomplete information without turning a claim about typical birds into a universal premise. [@r35Nonmonotonic, §1]

## When defaults compete

Outside simple examples, two defaults can support incompatible conclusions. Some systems use priority, such as preferring an applicable rule for a narrower class. Others consider more than one admissible set of conclusions. A skeptical treatment accepts only conclusions that hold across the alternatives. A credulous treatment can accept a conclusion that holds in at least one admissible alternative. The choice matters when evidence leaves the conflict unresolved. [@r35Nonmonotonic]

See also [logic](01-LOGIC.md) and [induction and underdetermination](29-INDUCTION-AND-UNDERDETERMINATION.md).

See also [Free Logic and Empty Names](50-FREE-LOGIC-EMPTY-NAMES.md).

See also [Relevant Logic and Implication](57-RELEVANT-LOGIC-IMPLICATION.md).

## What makes an analogy work

- [The case that tests a precedent](../logic/THE-CASE-THAT-TESTS-A-PRECEDENT.md) · How can changing one fact weaken an argument that two fictional cases deserve the same result?
