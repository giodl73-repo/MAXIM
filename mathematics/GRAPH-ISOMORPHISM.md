# Graph isomorphism

Two graphs are isomorphic if their vertices can be paired one to one so that two vertices are adjacent in the first graph exactly when their partners are adjacent in the second. The pairing preserves which vertices are joined, even when the vertices have different names or the drawings put them in different positions. [@r46DiscreteGraphIntro]

## Check the mapping

Take a graph with vertices A, B, C, and D and edges AB, BC, and CD. A second graph has vertices 1, 2, 3, and 4 and edges 13, 34, and 24. Pair A with 1, B with 3, C with 4, and D with 2. The three edges become 13, 34, and 42, exactly the edges in the second graph. Because the pairing uses each vertex once and accounts for every edge in both graphs, it is an isomorphism. [@r46DiscreteGraphIntro]

## Equal degrees can hide different connectivity

A six-vertex cycle and a graph made of two disjoint triangles each have six vertices of degree two. The cycle has a path between every pair of vertices, so it has one connected component. The two triangles have two connected components. A pairing that preserves edges would also carry each path to a path. Since the component counts differ, these graphs cannot be isomorphic. Their equal degree sequences establish only that a first necessary check has passed. [@r46DiscreteGraphIntro]

## See also

- [Combinatorics and graphs](17-COMBINATORICS-GRAPHS.md)
