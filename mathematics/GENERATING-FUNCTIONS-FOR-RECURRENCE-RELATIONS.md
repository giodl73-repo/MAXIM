# Generating functions for recurrence relations

An ordinary generating function records a sequence as coefficients of a formal power series. Multiplying by `x` shifts those coefficients by one position, so a recurrence relating neighbors can become an equation involving the whole series. The initial condition supplies terms absent from the shifted series. [@r65B505, solving recurrences]

## Convert a one-step recurrence

Let `a[0]=1` and `a[n]=2a[n−1]` for `n ≥ 1`. Put `A(x)=Σ(n ≥ 0) a[n]x^n`. The series `A(x)-1` has no constant term and has coefficient `a[n]` at `x^n` for `n ≥ 1`. The recurrence makes it equal to `2xA(x)`. Thus `A(x)=1/(1-2x)`, whose coefficients are `1,2,4,8,…`. The calculation is formal and compares coefficients without requiring a value for `x`. [@r65B505, shifts and coefficient extraction]

## See also

- [Power Series: Taylor, Convergence, and the Functions Behind the Functions](04-POWER-SERIES.md)
