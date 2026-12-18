# The law of total variance

The law of total variance splits variation into two parts. If X is a measured quantity and G identifies its group, then Var(X) = E[Var(X | G)] + Var(E[X | G]). The first term averages the variances within groups. The second measures the variation of the group means around the overall mean. Both terms use the probabilities of the groups. [@r48TotalVariance]

## A weighted example

Let group A occur with probability one quarter and give values 0 and 2 equally often. Let group B occur with probability three quarters and give 4 and 6 equally often. The group means are 1 and 5, and both within-group variances are 1. The overall mean is 4. The variance of the means is (1/4)(1 − 4)² + (3/4)(5 − 4)² = 3. Total variance is therefore 1 + 3 = 4. Directly using the probabilities 1/8, 1/8, 3/8, and 3/8 for the four outcomes gives the same result.

## Why the two terms add

Within a group, write each value's deviation from the overall mean as its deviation from the group mean plus the group mean's deviation from the overall mean. When the sum is squared and averaged, the cross term vanishes because deviations from the group mean average to zero within each group. This applies when X has a finite second moment. [@r48TotalVariance]

## See also

- [Random variables](02-RANDOM-VARIABLES.md)
- [Conditional expectation as a random variable](10-CONDITIONAL-EXPECTATION-AS-A-RANDOM-VARIABLE.md)
