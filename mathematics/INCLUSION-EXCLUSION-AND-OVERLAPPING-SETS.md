# Inclusion–exclusion and overlapping sets

Inclusion–exclusion counts the union of sets with overlapping members. Adding the sizes of two sets counts a shared member twice. Subtracting the size of their intersection restores a single count for each shared member. With three sets, a member of all three is counted three times at first and then subtracted three times with the pairwise overlaps. It must be added back once. [@r65B502, principle of inclusion–exclusion]

## Count participants across three activities

Suppose 12 people attend A, 10 attend B, and 8 attend C. The pairwise overlap counts for A–B, A–C, and B–C are 4, 3, and 2, and one person attends all three. The union has `12+10+8-4-3-2+1=22` people. The pairwise counts include the person in all three sets. That convention is what makes the final correction necessary. [@r65B502, overlapping outcomes]

## See also

- [Sets and set operations](26-SETS-AND-SET-OPERATIONS.md)
