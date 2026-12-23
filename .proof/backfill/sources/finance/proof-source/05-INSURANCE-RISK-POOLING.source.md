---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 05-INSURANCE-RISK-POOLING.md or promote .proof/backfill/sources/finance/proof-source/05-INSURANCE-RISK-POOLING.source.md after review"
proof_original: "05-INSURANCE-RISK-POOLING.md"
proof_repair_command: "proof backfill 05-INSURANCE-RISK-POOLING.md --output-source .proof/backfill/sources/finance/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:finance:insurance-risk-pooling
kind: guide
module: finance
section: finance
title: "Insurance and Risk Pooling"
status: in-review
source_custody: partial
current_path: finance/05-INSURANCE-RISK-POOLING.md
canonical_path: finance/05-INSURANCE-RISK-POOLING.md
backsource_ids: [proof-backfill:finance:05-insurance-risk-pooling, git-history:finance:05-insurance-risk-pooling]
concepts: [insurance, risk, pooling]
root_concepts: [insurance, risk]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 05 — Insurance and Risk Pooling

## The Big Picture

```
Many participants -> premiums -> pool and capacity -> covered claims
Each policy -----------------> deductible, limit, exclusions
```

## Separate the terms from the pool

An insurance policy specifies the events and amounts the insurer agrees to cover. A premium is the price paid for coverage. A deductible is a part of a loss the insured bears according to the contract. A limit bounds the insured payment, and exclusions define circumstances outside the coverage. Pooling spreads the financial effect of specified losses across many participants. [@expNaicInsurance] [@expOpenInsurance]

## Worked comparison — Same expected loss, different risks

A fictional pool covers 1,000 independently exposed items. Each item has a 1% annual probability of a covered $1,000 loss. Under these simplified assumptions, expected annual loss is **$10 per item** and **$10,000 in total**. The realized total can vary. If all items are exposed to one common event with a 1% probability, the expected total remains $10,000, but the event would produce a **$1 million** loss all at once. Capacity to pay depends on how losses vary together as well as the mean.

Now add a $200 deductible and a $600 payout limit to the illustrative policy. An included $1,000 loss produces a $600 payout under the assumed rule: subtract $200 and cap the remaining $800 at $600. The insured bears $400 of that loss. A loss excluded by the policy yields zero payment.

## Participation and information

Adverse selection can arise when people who anticipate higher losses are more likely to enroll at a common price and the insurer has less information about their risk. For example, if lower-risk people leave, the remaining group may have higher average expected losses. This is a claim about which risks enter the pool. The effect of coverage on behavior after enrollment is a separate information problem. [@expOpenInsurance, Adverse Selection and Moral Hazard]

## Common Confusion Points

**Expected claims and price are different quantities.** Expenses, capital, reinsurance, and uncertainty can all affect prices. The example isolates expected loss and variation.

## Decision Cheat Sheet

| Question | Start with |
| --- | --- |
| Is a loss covered? | Covered events, conditions, and exclusions |
| What would the insurer pay? | Deductible, payout limit, and calculation order |
| Can the pool absorb coincident losses? | Dependence between exposures and available capacity |
| Is the enrollment mix changing? | Evidence on who joins or leaves and their expected risks |

See also [Cooperatives and Mutuals](../economics/10-COOPERATIVES-MUTUALS.md).

## Related readings

- [Governance rights in a mutual insurer](GOVERNANCE-RIGHTS-IN-A-MUTUAL-INSURER.md)
- [Deductibles and reported claim frequency](DEDUCTIBLES-AND-REPORTED-CLAIM-FREQUENCY.md)
- [Unearned premium reserves and claims reserves](UNEARNED-PREMIUM-RESERVES-AND-CLAIMS-RESERVES.md)
- [Aggregate limits in insurance contracts](AGGREGATE-LIMITS-IN-INSURANCE-CONTRACTS.md)
- [Subrogation after an insured loss](SUBROGATION-AFTER-AN-INSURED-LOSS.md)
