---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 05-PUBLIC-DEBT.md or promote .proof/backfill/sources/economics/proof-source/05-PUBLIC-DEBT.source.md after review"
proof_original: "05-PUBLIC-DEBT.md"
proof_repair_command: "proof backfill 05-PUBLIC-DEBT.md --output-source .proof/backfill/sources/economics/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:economics:public-debt
kind: guide
module: economics
section: economics
title: "Public Debt"
status: in-review
source_custody: partial
current_path: economics/05-PUBLIC-DEBT.md
canonical_path: economics/05-PUBLIC-DEBT.md
backsource_ids: [proof-backfill:economics:05-public-debt, git-history:economics:05-public-debt]
concepts: [public, debt]
root_concepts: [public, debt]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 05 — Public Debt

## The Big Picture

```
Previous debt + interest - primary surplus + other adjustments = new debt
New debt / current nominal output = debt ratio
```

## Follow the stock and the flows

Public debt is the outstanding stock of liabilities within a defined government boundary. A deficit measures borrowing needs over a period under the accounting definition being used. The primary balance separates noninterest revenue and spending from interest payments. Government debt can also change when liabilities are recognized or the domestic currency value of foreign-currency debt changes. Comparing debt ratios requires a consistent government boundary and a comparable measure of output. [@b2IMF]

| Measure | Question it answers |
| --- | --- |
| Gross debt | How much debt is outstanding within the stated boundary? |
| Primary balance | What is revenue minus noninterest expenditure? |
| Maturity schedule | Which amounts have to be paid or refinanced, and when? |
| Debt-to-GDP ratio | How large is the stock relative to annual nominal output? |

## Worked example — Debt rises and the ratio falls

Suppose outstanding debt is 100 units, nominal GDP is 200, the stock accrues five units of interest, and the primary balance is zero. Assume no other stock adjustments. Debt rises to 105. If nominal GDP rises to 216, the ratio drops from 50% to about 48.6%. The same interest bill produces a higher ratio if output stays at 200. This isolates the arithmetic behind the effective interest and nominal growth comparison. A separate maturity schedule would show whether near-term refinancing is concentrated, something the ratio leaves open. [@b2IMF, Basic debt dynamics]

## Common confusion

**Interest bill and refinancing.** An interest bill reflects the terms on outstanding obligations. A refinancing need also includes principal due. A change in market rates reaches the budget at different speeds depending on maturities and rate resets. [@b2IMF]

See also [macroeconomics](04-MACROECONOMICS.md).

## Decision Cheat Sheet

- Compare the coverage of debt statistics before comparing ratios.
- Trace interest, the primary balance, and other adjustments separately.
- Read the maturity and currency composition alongside aggregate debt.

## Related readings

- [Public debt maturity and refinancing in government budgets](PUBLIC-DEBT-MATURITY-AND-REFINANCING-IN-GOVERNMENT-BUDGETS.md)
