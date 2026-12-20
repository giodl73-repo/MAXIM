# Euler's formula for plane graphs

For a finite connected graph drawn in the plane without crossings, Euler’s formula says `V-E+F=2`. The face count includes the unbounded region outside the drawing. One way to see why the expression stays fixed is to delete an edge on a cycle. The deletion keeps the graph connected and merges two faces, reducing both `E` and `F` by one. [@r65B504, Euler’s formula and proof]

## Check a square with one diagonal

The drawing has four corner vertices, five edges, and three faces, including the outside. Substitution gives `4-5+3=2`. Removing the diagonal merges the two triangular faces. The formula then gives `4-4+2=2`. Continued deletion of cycle edges eventually produces a tree, with `E=V-1` and one face, which gives the same value. [@r65B504, planar faces and Euler’s formula]

## See also

- [Combinatorics and Graph Theory — Complete Reference](17-COMBINATORICS-GRAPHS.md)
