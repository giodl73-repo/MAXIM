# Two boxes for a multiple-cause mortality query

A researcher wants to count deaths with diabetes and at least one of two other conditions recorded on the same certificate. The list of codes looks right, yet a test record mentioning diabetes alone passes the filter. Check the layout of the query.

## Try one record against both arrangements

In the 1999–2020 Multiple Cause of Death dataset on CDC WONDER, several codes entered in one selection box act as alternatives. Any one match qualifies. An entry for diabetes alone would therefore pass if all the codes shared a box. [@r100b6g030s1, About Boolean AND queries, codes in the same box]

Move the diabetes codes to the lower box. Keep hypertensive renal disease and chronic ischemic heart disease together above. The query now requires a match in each box. [@r100b6g030s1, About Boolean AND queries, example with I12, I25 and E10–E14]

The diabetes-only record drops out. A certificate listing diabetes and either of the other conditions still qualifies. This selection establishes co-occurrence on a record, leaving causal relationships open.

## See also

- [A break in a cause-of-death series](A-BREAK-IN-A-CAUSE-OF-DEATH-SERIES.md)
- [Why the 1972 mortality file needs a sampling note](WHY-THE-1972-MORTALITY-FILE-NEEDS-A-SAMPLING-NOTE.md) · Did US statisticians collect multiple-cause details from every death certificate each year?
