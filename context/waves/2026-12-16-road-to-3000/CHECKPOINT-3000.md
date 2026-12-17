# 3,000-article checkpoint

The final release adds 95 articles in slots 289–383. MAXIM now has
3,000 published articles, an increase of 383 from the 2,617 baseline.

| Dewey main class | At 2,617 | At 3,000 |
| --- | ---: | ---: |
| 000 | 500 | 508 |
| 100 | 100 | 142 |
| 200 | 37 | 89 |
| 300 | 226 | 291 |
| 400 | 48 | 96 |
| 500 | 556 | 566 |
| 600 | 626 | 634 |
| 700 | 251 | 291 |
| 800 | 52 | 112 |
| 900 | 221 | 271 |

The pull request build passed on `ac97cb60555e9504d578895656f5a7fea9382e5a`.
Pull request 14 merged as `c2b38cf1640444494387a0f0e361361de69f2956`.
[Pull request](https://github.com/giodl73-repo/MAXIM/pull/14)

The production build and deployment passed. The coverage report matched
the exact set of 3,000 Dewey catalog routes and confirmed that every
article had inline citations and appeared in search, the directory, and
Explore. The live build manifest reported the merge revision. Public
checks of the Northern Adriatic, Guaraní bilingualism, and little
magazines articles returned HTTP 200 with rendered citations and
backlinks. [Production run](https://github.com/giodl73-repo/MAXIM/actions/runs/49966685158)
