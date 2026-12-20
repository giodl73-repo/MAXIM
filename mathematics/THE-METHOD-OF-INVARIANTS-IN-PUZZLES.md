# The method of invariants in puzzles

An invariant is a property that remains unchanged under the permitted moves of a system. To use it for a puzzle, specify the state, prove that each type of move preserves the property, and compare the starting and target values. If those values differ, no sequence of the permitted moves can reach the target. [@mitCountingText, invariants and state machines]

## Track parity in a two-counter puzzle

Start with counters at `(0,0)`. A move adds one to both counters or subtracts one from either counter and adds one to the other. The sum changes by two or by zero. Its parity stays even, so `(2,3)`, whose sum is five, cannot be reached. The proof uses preservation under each move and a comparison at the endpoints. A target with an even sum passes this particular test and may still require a construction or another invariant. [@mitCountingText, preserved invariants]

## See also

- [Combinatorics and Graph Theory — Complete Reference](17-COMBINATORICS-GRAPHS.md)
