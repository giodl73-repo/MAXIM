# The intermediate value theorem and root existence

The intermediate value theorem says that a continuous real function on a closed interval takes every value between its values at the endpoints. If those values have opposite signs, zero is among the values the function must attain. This establishes existence, without specifying where the zero lies or how many there are. [@r65B510, Intermediate Value Theorem]

## Show that a cubic has a root inside an interval

For `f(x)=x^3+x-1`, continuity on `[0,1]` follows because it is a polynomial. Since `f(0)=-1` and `f(1)=1`, the theorem gives a point `c` strictly between 0 and 1 with `f(c)=0`. A numerical method can then narrow the interval, and a separate monotonicity argument can address uniqueness. A sign change across a jump discontinuity need not imply a root, which is why continuity is a premise. [@r65B510, root existence example]

## See also

- [Numerical Methods — Complete Reference](19-NUMERICAL-METHODS.md)
