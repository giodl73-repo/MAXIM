# 2,810-article checkpoint

The second release adds 95 articles in slots 99–193. Together with the
first release, it adds 193 articles to the 2,617-article baseline.

| Dewey main class | At 2,715 | At 2,810 | Added |
| --- | ---: | ---: | ---: |
| 000 | 502 | 504 | 2 |
| 100 | 111 | 121 | 10 |
| 200 | 50 | 63 | 13 |
| 300 | 243 | 259 | 16 |
| 400 | 60 | 72 | 12 |
| 500 | 559 | 561 | 2 |
| 600 | 628 | 630 | 2 |
| 700 | 261 | 271 | 10 |
| 800 | 67 | 82 | 15 |
| 900 | 234 | 247 | 13 |

Source-corpus checks passed for the 19 modules affected by the second
release. The pull request build passed on
`8c12246c2966a320f313930a7ae6f58cb84220c7`. Its coverage report matched
every article route in the checkpoint Dewey catalog.
[Pull request build](https://github.com/giodl73-repo/MAXIM/actions/runs/49943715297)

Pull request 12 merged as `d9f631c15ab14fb8825cfd764de8b4467979b290`.
The production build and deployment passed. Its report again matched
all catalog routes and counted 2,810 articles with inline citations and
2,810 in each of the directory, search index, and Explore. The public build
manifest returned the same revision, and the Gulf pearling towns article
returned HTTP 200 with rendered citations.
[Production run](https://github.com/giodl73-repo/MAXIM/actions/runs/49947562057)
