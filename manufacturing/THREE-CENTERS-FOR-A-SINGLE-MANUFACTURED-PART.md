# Three centers for a single manufactured part

Three different centers for a single housing sound like a translation error. A model checking report lists a solid body, a separate surface near one end and a curve along a rim. All three sets of coordinates appear under one part identifier.

## Match the quantity to its geometry

A design system can export calculated properties so the receiving system has something to compare after import. [@r100b3g033s1, Validation Properties in the description of reports] The AP242 XML guidance treats independent solids, surfaces and curves as separate classes. Each class can have its own centroid. [@r100b3g034s1, section 13.2, list following figure 49]

Look at the neighboring quantities in the report. Volume belongs with solid geometry. Curve length identifies the curve group. Surface area alone can be ambiguous because the solid group can include that measurement too.

Compare corresponding classes across the two systems. The center of a curve running along one edge would be a poor test of the housing’s solid centroid even if every coordinate transferred perfectly.

## See also

- [Dimensional Inspection in Small-Batch Production](DIMENSIONAL-INSPECTION-IN-SMALL-BATCH-PRODUCTION.md)
- [A tolerance the viewer shows and the inspector cannot query](A-TOLERANCE-THE-VIEWER-SHOWS-AND-THE-INSPECTOR-CANNOT-QUERY.md) · How could a dimension survive a design file transfer yet disappear from a machine-readable inspection plan?
