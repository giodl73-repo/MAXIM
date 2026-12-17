# 2,715-article checkpoint

Slots 1–98 are drafted and linked in navigation and related entries. The
render check covered 536 citation calls and backlinks. DEWEY compared the
working catalog with the 2,617-entry published baseline by article path and
reported 98 additions, zero removals, and zero changes to baseline entries.
The additions use the provisional divisions in the delivery ledgers.

| Dewey class | Published baseline | Checkpoint catalog | Added |
| --- | ---: | ---: | ---: |
| 000 Computer science, information, and general works | 500 | 502 | 2 |
| 100 Philosophy and psychology | 100 | 111 | 11 |
| 200 Religion | 37 | 50 | 13 |
| 300 Social sciences | 226 | 243 | 17 |
| 400 Language | 48 | 60 | 12 |
| 500 Science | 556 | 559 | 3 |
| 600 Technology | 626 | 628 | 2 |
| 700 Arts and recreation | 251 | 261 | 10 |
| 800 Literature | 52 | 67 | 15 |
| 900 History and geography | 221 | 234 | 13 |

Philosophy and psychology, religion, language, and literature account for
51 of the 98 additions. Religion, language, and literature are still the
three smallest classes by entry count. Class totals measure breadth at
the class level. The division catalog and article scopes supply the
detail needed to judge which individual gaps still need work.

The full local build matched all 2,715 Dewey paths to rendered article
routes. Its audit found inline citations, directory links, MkDocs search
coverage, and Explore coverage for all 2,715 articles. The Explore index
contained 46,247 page and section records. Source-corpus validation passed
for the 15 modules represented in the first 98 additions in the working
checkout. The release branch and public deployment are checked separately.

PR #11 merged as `1231d111bed1fa2804d541f5eaaebeb7ba6ec2a0`.
[Production Pages run 49935550498](https://github.com/giodl73-repo/MAXIM/actions/runs/49935550498)
passed both build and deployment. Its audit counted 2,715 cited articles in
the directory, MkDocs search, and Explore. The public build manifest returned
the merged commit, and the new Java Sea article returned HTTP 200 with its
expected title and rendered references.
