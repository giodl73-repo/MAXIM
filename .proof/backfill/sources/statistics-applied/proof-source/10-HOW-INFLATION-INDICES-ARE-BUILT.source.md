---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 10-HOW-INFLATION-INDICES-ARE-BUILT.md or promote .proof/backfill/sources/statistics-applied/proof-source/10-HOW-INFLATION-INDICES-ARE-BUILT.source.md after review"
proof_original: "10-HOW-INFLATION-INDICES-ARE-BUILT.md"
proof_repair_command: "proof backfill 10-HOW-INFLATION-INDICES-ARE-BUILT.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:how-inflation-indices-are-built
kind: guide
module: statistics-applied
section: statistics-applied
title: "How Inflation Indices Are Built"
status: in-review
source_custody: partial
current_path: statistics-applied/10-HOW-INFLATION-INDICES-ARE-BUILT.md
canonical_path: statistics-applied/10-HOW-INFLATION-INDICES-ARE-BUILT.md
backsource_ids: [proof-backfill:statistics-applied:10-how-inflation-indices-are-built, git-history:statistics-applied:10-how-inflation-indices-are-built]
concepts: [how, inflation, indices, are, built]
root_concepts: [how, inflation]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 10 — How Inflation Indices Are Built

## The Big Picture

```
Observed prices -> comparable price relatives -> expenditure-weighted aggregates -> index change
```

## An index combines price movement with weights

A consumer price index measures price change for consumption within a stated population and scope. A statistical agency samples products and outlets or other price sources, links observations across periods, and combines item groups using weights. Weights reflect the relative expenditure importance of the categories under the chosen method. When products change, agencies use methods for replacement and quality adjustment to make prices comparable across time. [@b8BLScalc] [@b8BLSCPI]

| Stage | What to check |
| --- | --- |
| Scope and sample | Which households, products, and places the index represents |
| Matched observations | How a price is compared when a product changes or disappears |
| Aggregation | How changes in category prices are combined and weighted |
| Release | Which dates, adjustments, and comparison window the reported change uses |

## Worked example — Two categories, different contributions

Use a simplified fixed-weight basket with food at 25% and all other purchases at 75%. If food prices rise 8% while the other category rises 2%, the weighted change is 3.5% in this example. Food contributes two percentage points and other purchases contribute 1.5. Real indices aggregate many more groups and may use different methods at different stages. The example isolates how the weights help explain why an index change can be smaller than the change in a conspicuous category. [@b8BLScalc]

## Common confusion

**Price level and inflation rate.** An index measures a level relative to a reference. The percentage change between two index values measures inflation for the chosen period. A lower positive rate means the index rose more slowly over that comparison. [@b8BLSCPI]

See also [survey sampling](06-SURVEY-SAMPLING.md).

## Decision Cheat Sheet

- State whose purchases and which items the index represents.
- Confirm what the weights and aggregation method describe.
- Specify the time interval and whether adjustment was applied.

## Further reading in MAXIM

- [Price Collection in Informal Markets](14-PRICE-COLLECTION-INFORMAL-MARKETS.md)
