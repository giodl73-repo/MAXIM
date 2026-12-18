# Incomplete lineage sorting

**Incomplete lineage sorting** occurs when genetic lineages present in an ancestral population persist across species splits. The history of sampled copies of a gene can then disagree with the order in which the species diverged. [@degnan-rosenberg-gene-trees-wave2]

## Following copies through two splits

Suppose species C separates first from the ancestor of A and B, and that A and B split soon afterward. Two ancestral versions of a gene may be present across the first split and persist in the common population of A and B until their split. If sampled copies in A and C descend from one ancestral version and the copy in B from the other, the gene tree can group A with C.

```text
Species splits: ((A, B), C)
Gene copies:    ((A, C), B)
```

Looking backward, the sampled copies in A and B failed to meet in a common ancestor during the interval between the two splits. Once traced into the older population, either might share an ancestor with the copy from C first. Short intervals between splits can make this outcome more likely. [@degnan-rosenberg-gene-trees-wave2]

Introgression can produce a discordant tree through gene flow after divergence. Tree estimation can also give a misleading result if the sequence carries too little information. One discordant gene tree cannot distinguish those explanations on its own. [@degnan-rosenberg-gene-trees-wave2]

## See also

- [Phylogenetics and Molecular Clocks](05-PHYLOGENETICS.md)
- [Common ancestry](15-COMMON-ANCESTRY.md)
