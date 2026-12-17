# Conditional Expectation as a Random Variable

The expected value of a die roll is 3.5. If someone tells you only whether it landed odd or even, your expected value becomes 3 on hearing “odd” and 4 on hearing “even.” Before the announcement, the answer you will give is itself a random variable. It takes a constant value within each group of outcomes that the announcement leaves indistinguishable. [@r35MahajanCondition]

## What the definition preserves

For an integrable random variable $X$ and information represented by a sigma-algebra $\mathcal G$, $E[X\mid\mathcal G]$ is a $\mathcal G$-measurable random variable whose integral over every event in $\mathcal G$ equals the corresponding integral of $X$. The measurability condition limits what the answer can depend on. The integral condition preserves the average on every group the observer can distinguish. The variable is unique up to events of probability zero. [@r35MahajanCondition]

In the die example, averaging the two possible answers, each with weight one half, returns 3.5. The tower property generalizes this calculation. If $\mathcal H\subseteq\mathcal G$, then averaging $E[X\mid\mathcal G]$ with respect to the coarser information $\mathcal H$ yields $E[X\mid\mathcal H]$. This is why a multistage model can average within groups first and average across groups afterward. [@r35MahajanCondition]

## See also

- [probability statistics](00-OVERVIEW.md)
