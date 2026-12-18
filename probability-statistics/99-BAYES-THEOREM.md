# Bayes' theorem

Bayes' theorem relates the probability of a hypothesis after observing evidence to the probability of that evidence under the hypothesis. If A is a possible source and D is an observed defect, then **P(A | D) = P(D | A) × P(A) / P(D)**, provided P(D) is positive. The probability that an item from A is defective and the probability that a defective item came from A answer different questions. [@r42PennBayes]

## Two factories

Suppose factory A supplies 80 percent of a warehouse's items and factory B supplies 20 percent. A has a 1 percent defect rate and B has a 3 percent rate. In 10,000 items with these proportions, the expected counts are:

| Factory | Items | Defective items |
| --- | ---: | ---: |
| A | 8,000 | 80 |
| B | 2,000 | 60 |
| Total | 10,000 | 140 |

A randomly selected item has a 20 percent chance of coming from B before its condition is known. Among defective items, B accounts for 60 of the expected 140, so P(B | D) = 60/140, about 43 percent. [@r42PennBayes]

## Why production volume matters

The higher defect rate makes B more likely as a source once the defect is observed. A still supplies more of the defective items because it makes four times as many items overall. Bayes' theorem accounts for both the initial production shares and the defect rates that supply the evidence. [@r42PennBayes]

## See also

- [Bayesian Statistics](06-BAYESIAN-STATISTICS.md)
