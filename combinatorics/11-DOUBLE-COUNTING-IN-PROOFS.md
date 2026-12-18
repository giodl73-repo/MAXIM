# Double counting in proofs

**Double counting** proves an identity by finding two expressions that count the same finite set. In a graph with a triangle on A, B, and C and one more edge from C to D, the degrees are 2, 2, 3, and 1. Their sum is 8, twice the four edges. The example illustrates the degree-sum identity. [@osu-double-counting-wave2]

## Counting incidences

In any finite simple undirected graph, count ordered pairs (v, e) where vertex v is an endpoint of edge e. Group the pairs by vertex and each vertex contributes its degree. Group them by edge and each edge contributes two pairs, one for each endpoint. The sum of the degrees therefore equals twice the number of edges. Each grouping includes every incidence exactly once, even though it collects them into different groups. [@osu-double-counting-wave2]

## See also

- [Counting Basics and the Twelvefold Way](01-COUNTING-BASICS.md)
