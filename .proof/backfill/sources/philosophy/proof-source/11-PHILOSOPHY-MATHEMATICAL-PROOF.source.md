---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 11-PHILOSOPHY-MATHEMATICAL-PROOF.md or promote .proof/backfill/sources/philosophy/proof-source/11-PHILOSOPHY-MATHEMATICAL-PROOF.source.md after review"
proof_original: "11-PHILOSOPHY-MATHEMATICAL-PROOF.md"
proof_repair_command: "proof backfill 11-PHILOSOPHY-MATHEMATICAL-PROOF.md --output-source .proof/backfill/sources/philosophy/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:philosophy:philosophy-mathematical-proof
kind: guide
module: philosophy
section: philosophy
title: "Philosophy of Mathematical Proof"
status: in-review
source_custody: partial
current_path: philosophy/11-PHILOSOPHY-MATHEMATICAL-PROOF.md
canonical_path: philosophy/11-PHILOSOPHY-MATHEMATICAL-PROOF.md
backsource_ids: [proof-backfill:philosophy:11-philosophy-mathematical-proof, git-history:philosophy:11-philosophy-mathematical-proof]
concepts: [philosophy, mathematical, proof]
root_concepts: [philosophy, mathematical]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 11 — Philosophy of Mathematical Proof

## The Big Picture

```
Statement + premises -> valid derivation -> justified theorem
                                    + can reveal why the result holds
```

## Proof can establish and explain

A mathematical proof establishes a conclusion from premises using acceptable inferences. Philosophers of mathematics also ask what makes a proof explanatory. Several proofs can establish the same theorem while highlighting different features of it. One can give a quick test of validity, another reveal a symmetry, and another show how the result extends. Explanatory value depends in part on the question posed about the theorem. [@b2MathExplain]

| Assessment | Question |
| --- | --- |
| Validity | Does the conclusion follow from the stated premises? |
| Transparency | Can a reader identify what each step contributes? |
| Explanatory relevance | Which feature of the objects accounts for the result? |
| Generalization | Which steps survive when the conditions change? |

## Worked comparison — The sum of the first n odd numbers

The identity is that the first n positive odd numbers sum to n squared. An induction checks the case n = 1 and then adds the next odd number, 2n + 1. Since n² + 2n + 1 equals (n + 1)², the claim follows for every positive integer n.

A diagram proof starts with a one-cell square. To grow an n by n square into an (n + 1) by (n + 1) square, attach a row of n cells, a column of n cells, and one corner cell. This displays the same 2n + 1 added cells. The induction makes the logical structure explicit. The square construction answers why the odd increments appear: they are the successive borders of squares. Another reader testing a general algebraic claim might value the induction more. This is a worked illustration of the distinction between establishing and explaining a result. [@b2MathExplain]

## Common confusion

**Examples and the general case.** A diagram showing only the growth of a 3 by 3 square illustrates the pattern. Its proof value comes from giving a construction that applies to arbitrary n. Verifying several cases gives evidence for a conjecture and can help find a general argument. [@b2MathExplain]

See also [logic](01-LOGIC.md).

## Decision Cheat Sheet

- Check the premises and conclusion before judging explanatory value.
- Identify the feature the reader is trying to understand.
- Compare proofs by the structure each makes visible and the results it can extend to.
