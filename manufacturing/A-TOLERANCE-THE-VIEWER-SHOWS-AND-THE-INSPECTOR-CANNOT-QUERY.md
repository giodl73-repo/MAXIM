# A tolerance the viewer shows and the inspector cannot query

A supplier receives a STEP file for a machined plate. The viewer shows the diameter tolerance beside a hole exactly where the designer placed it. The inspection planner cannot retrieve the tolerance as a property of the hole.

## Check two forms of the same annotation

STEP can carry product and manufacturing information, often shortened to PMI, between design and inspection systems. [@r100b3g033s1, What is STEP?] Graphic PMI describes the appearance of an annotation, including where its lines and symbols sit. Semantic PMI gives software an interpretation of features such as dimensions and tolerances. [@r100b3g033s1, descriptions of the semantic and graphic PMI reports]

Look at the reports for both kinds of PMI in the exchanged file. If only the graphic appears there, the next question concerns what the sender exported. If the semantic entry also survives, check what the receiving application imported. A screenshot of the correct label settles only the appearance question.

## See also

- [GD&T and Tolerancing (ASME Y14.5)](01-GDT-TOLERANCING.md)
- [Three branches for two part numbers](THREE-BRANCHES-FOR-TWO-PART-NUMBERS.md) · What should an assembly count report when the same roller appears twice?
