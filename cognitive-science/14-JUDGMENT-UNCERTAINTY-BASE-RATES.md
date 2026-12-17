---
maxim_schema: maxim.frontmatter.v1
id: maxim:cognitive-science:judgment-uncertainty-base-rates
kind: guide
module: cognitive-science
section: cognitive-science
title: "Judgment Under Uncertainty and Base Rates"
status: in-review
source_custody: partial
current_path: cognitive-science/14-JUDGMENT-UNCERTAINTY-BASE-RATES.md
canonical_path: cognitive-science/14-JUDGMENT-UNCERTAINTY-BASE-RATES.md
---
# 14 — Judgment Under Uncertainty and Base Rates

## The Big Picture

```
starting population -> base-rate groups
                               |
                    evidence within each group
                               |
                    all cases with that evidence
```

A base rate is the frequency of a category in a specified reference population before an additional clue is considered. When evidence occurs in several categories, a judgment about the source of that evidence depends on both its accuracy within each category and the initial size of those categories. Base-rate neglect describes cases in which judgments give too little weight to the initial frequency. [@r3GigerenzerHoffrage] [@r3CognitiveIllusionsReview]

| Question | What it counts |
| --- | --- |
| How common is a defect before inspection? | Defective parts among all parts in the lot |
| How sensitive is the flag? | Flagged parts among the defective parts |
| How often is there a false flag? | Flagged parts among the sound parts |
| Given a flag, how likely is a defect? | Defective parts among all flagged parts |

## Following every flag

Suppose a lot has 1,000 parts, 20 defective and 980 sound. An inspector’s rule flags 90% of defective parts and 5% of sound parts. Applied at those rates, the rule gives 18 flags among defective parts and 49 among sound parts. The chance that a flagged part is defective is about 27%, or 18 out of 67. The larger group of sound parts contributes more flags even though its flag rate is low. [@r3GigerenzerHoffrage, frequency formats]

## Why the description matters

Gigerenzer and Hoffrage found that presenting nested counts often improved performance on Bayesian inference problems. Counts preserve the relation between the starting population and the subset in which the evidence appears. They also show what depends on the reference group. If a different production line has a higher defect rate, the probability of a defect given a flag can rise even if the inspector’s rule performs the same within each category. [@r3GigerenzerHoffrage] [@r3CognitiveIllusionsReview]

## Related entries

- [Reasoning and Judgment](03-REASONING-JUDGMENT.md) introduces heuristics and Bayesian judgment.
- [Experimental Philosophy and the Use of Intuitions](../philosophy/39-EXPERIMENTAL-PHILOSOPHY-INTUITIONS.md) examines how changes to a question can change the responses it elicits.
