# Three branches for two part numbers

Open the assembly tree in an exchanged model of a small carriage. Its three branches represent a frame and two identical purchased rollers. The parts list contains just two stock numbers, yet an assembly check reports three children at the top node.

## Count positions in the assembly

The AP242 XML practice counts the occurrences immediately under each parent. Each use of the roller occupies a separate position even when both point back to a common design. [@r100b3g034s1, section 13.1.1, Number of Children and figure 47]

Suppose the frame now expands into a crosspiece and two rails. The carriage still has three direct children. The frame also has three, counted in a separate comparison. [@r100b3g034s1, section 13.1, validation properties recorded at each node]

When comparing a supplier’s model with the shop copy, mark the parent beside every count. A mismatch at the frame could disappear inside a grand total that happened to include an extra piece elsewhere.

## See also

- [Industry 4.0: Cyber-Physical Manufacturing](09-INDUSTRY-40.md)
- [An imaginary cube in an assembly check](AN-IMAGINARY-CUBE-IN-AN-ASSEMBLY-CHECK.md) · Why would a model exchange report give a heavy base and a light cover equal weight?
