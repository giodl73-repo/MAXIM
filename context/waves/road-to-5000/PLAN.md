# Road to 5,000

The baseline is the [published 4,000-entry Dewey catalog](../road-to-4000/DEWEY-ENTRIES.tsv) at commit `99ecd60d9405a5e64590b5b36441f98ddecca1f9`. Add 1,000 distinct encyclopedia entries in five releases of 200. Use the Dewey class to budget space and the reader's question to determine the scope of an entry.

The [slot map](SLOTS.tsv) allocates all 1,000 positions across 40 subject clusters. The [candidate ledger](CANDIDATES.tsv) names a topic for each position. Its provisional Dewey classes follow the budget. Assign three-digit divisions and check substantive overlap during commissioning. A normalized title comparison against the 4,000-entry catalog checks identical names. The [coverage review](COVERAGE-REVIEW.tsv) begins the article-level comparison against existing articles.

## Coverage and release budget

| Dewey | At 4,000 | Add | Per release | At 5,000 |
| --- | ---: | ---: | ---: | ---: |
| 000 | 523 | 35 | 7 | 558 |
| 100 | 262 | 115 | 23 | 377 |
| 200 | 204 | 105 | 21 | 309 |
| 300 | 421 | 125 | 25 | 546 |
| 400 | 221 | 95 | 19 | 316 |
| 500 | 606 | 85 | 17 | 691 |
| 600 | 674 | 65 | 13 | 739 |
| 700 | 381 | 95 | 19 | 476 |
| 800 | 277 | 150 | 30 | 427 |
| 900 | 431 | 130 | 26 | 561 |
| Total | 4,000 | 1,000 | 200 | 5,000 |

Release at 4,200, 4,400, 4,600, 4,800, and 5,000. Each release reserves 130 foundational entries, 50 major branches, and 20 focused cases. The four priority classes (100, 200, 400, 800) gain 465 entries and rise from 24.1% to 28.6% of the catalog under the proposed allocation.

| Dewey | Cluster | Slots |
| --- | --- | ---: |
| 000 | Research discovery and bibliographies | 9 |
| 000 | Libraries and archives | 9 |
| 000 | Journalism and public information | 9 |
| 000 | Information organization | 8 |
| 100 | Knowledge, logic, and mind | 29 |
| 100 | Ethics and philosophical traditions | 29 |
| 100 | Development, personality, and social psychology | 29 |
| 100 | Memory, learning, and psychological evidence | 28 |
| 200 | Comparative religion and lived practice | 27 |
| 200 | Judaism, Christianity, and Islam | 26 |
| 200 | South and East Asian religious traditions | 26 |
| 200 | Indigenous and diasporic traditions | 26 |
| 300 | Government, citizenship, and law | 32 |
| 300 | Economics, work, and institutions | 31 |
| 300 | Education, welfare, and inequality | 31 |
| 300 | Migration, households, and communities | 31 |
| 400 | Sounds, grammar, and meaning | 24 |
| 400 | Language families and historical change | 24 |
| 400 | Writing, standardization, and language contact | 24 |
| 400 | Major languages and registers | 23 |
| 500 | Mathematical and statistical concepts | 22 |
| 500 | Matter, energy, and the universe | 21 |
| 500 | Earth, climate, and oceans | 21 |
| 500 | Evolution, organisms, and ecology | 21 |
| 600 | Public health and health systems | 17 |
| 600 | Food, agriculture, and land use | 16 |
| 600 | Energy, buildings, and infrastructure | 16 |
| 600 | Materials and manufacturing | 16 |
| 700 | Visual art and architecture | 24 |
| 700 | Music, dance, and theatre | 24 |
| 700 | Film, photography, and design | 24 |
| 700 | Sports, games, and crafts | 23 |
| 800 | Genres, periods, and literary forms | 38 |
| 800 | Literatures of Europe and the Americas | 38 |
| 800 | Literatures of Africa and the Middle East | 37 |
| 800 | Literatures of Asia and Oceania | 37 |
| 900 | Physical and human geography | 33 |
| 900 | Africa, Europe, and the Mediterranean | 33 |
| 900 | Asia and Oceania | 32 |
| 900 | The Americas and connected histories | 32 |

## Apply the five roles

1. **Reader Path Editor.** Search existing titles, aliases, and article text for the reader question. Record the closest route and the scope that already exists. Use **add**, **deepen**, or **improve discovery**. Only additions consume slots. Give each new article an inbound link from an existing related entry. For a focused case, check that readers can already reach an appropriate overview.
2. **Sources and Citations Editor.** Name an authoritative overview for a foundational synthesis and identify sources for consequential claims. For a focused case, name the passage, record, object, or dataset and its locator. Reuse matching bibliography records and record the edition or version where it affects the reading.
3. **Reference Integrity Auditor.** Compare the claimed scope with the underlying evidence, including important exceptions, historical boundaries, and disputed interpretations. Assign a provisional three-digit Dewey division from the article's main subject at commissioning. Record the reasoning when it could reasonably fit multiple divisions.
4. **Executable Evidence Auditor.** Reproduce worked results or procedure examples where present and keep the relevant inputs, versions, units, and observed result with the review. Run the full directory, Explore, search, citation, and backlink checks for each release. Repeat live acceptance against the deployed source commit.
5. **Learner Advocate.** Review the opening against the ordinary reader question. Name the subject and explain the main distinction before relying on terminology. Use a concrete example if it helps the reader understand the distinction.

## Commission the 4,200 release

For each candidate, record the cluster and proposed division, reader question, proposed scope, closest article and disposition, planned inbound route, and controlling source with a locator. Keep deepen and discovery work in the coverage review alongside the net-new slots. Fill any slot whose candidate overlaps an existing answer with a different question from the cluster. Confirm the class budget and all 200 scopes before treating the first batch as commissioned. Review the released batch before commissioning the next 200.

## Dewey reconciliation for the 4,600 roster

The preliminary review contains all 200 slots. The planned allocation and the provisional catalog classification count different things because four entries cross the class boundary of their original slot. Counts by catalog class remain provisional until commissioning.

| Dewey class | Planned slots | Provisional divisions |
| --- | ---: | ---: |
| 000 | 7 | 7 |
| 100 | 23 | 24 |
| 200 | 21 | 20 |
| 300 | 25 | 28 |
| 400 | 19 | 19 |
| 500 | 17 | 17 |
| 600 | 13 | 10 |
| 700 | 19 | 19 |
| 800 | 30 | 30 |
| 900 | 26 | 26 |
| Total | 200 | 200 |

- Slot 435 contributes to the religion coverage cluster through Hindu philosophical traditions. Its main subject is philosophy, and [OCLC places Hindu-Brahmanical philosophy in 181.4](https://entities.oclc.org/worldcat/ddc/E34rcwQhwTvrYVjtwMmXvb84HC).
- Slots 515, 519, and 523 contribute to the applied health systems cluster. The hospital and emergency services entries focus on how services are organized. The hospital assignment follows [OCLC's 362.11 schedule](https://www.oclc.org/content/dam/oclc/webdewey/help/300.pdf#page=140). The emergency services entry provisionally uses 362 for service organization. The school health entry provisionally uses 371 because it examines how services are delivered through schools. Retain these subjects in the applied health cluster when reviewing what the batch covers.

The 200 reviewed scopes retain the planned mix of 130 foundational entries, 50 major branches, and 20 focused cases. The 30 literature slots cover eight entries each for Asia and Oceania and for Africa and the Middle East, and seven each for Europe and the Americas and for genres and forms. The 26 geography and history slots cover seven each for Asia and Oceania and for the Americas and connected histories, and six each for Africa, Europe, and the Mediterranean and for physical and human geography.

The [preliminary review](BATCH-03-PRELIMINARY-REVIEW.tsv) records the current reader question, provisional division, source locator, nearest covered topic, and planned inbound route for all 200 slots. It includes replacement topics where the original question was already covered. Review the 4,400 release against the public catalog, Explore, and search before recording the 4,600 commissioning decision.

## 4,400 release review

The [production workflow](https://github.com/giodl73-repo/MAXIM/actions/runs/50219541710) built and deployed source commit `c47dc46f3c566a722f2af13c29d1338fba8790c4`. The rendered audit found 4,400 articles with inline citations and bibliography entries. Comparing the audited route sets against the 4,200 release yielded 200 additions and no removals.

The public build manifest matches the deployed source commit. The live catalog directory, Explore index, and MkDocs search index each contain exactly the 4,400 article routes in the production audit. The 4,600 commissioning review can proceed against this verified baseline.

## Commission the 4,600 release

The [commissioning roster](BATCH-03-COMMISSIONING.tsv) records the 200 entries to draft against the verified 4,400 release. The preliminary review preserves the scope and overlap decisions that led to this roster. Supporting evidence remains a drafting requirement wherever the scope calls for a second source or a primary example. Review the drafted entries for claim support, reproducible examples, and inbound links before release.

## Screen candidates for 4,800 and 5,000

A comparison of the remaining 400 candidate names with the 4,600 draft catalog found 12 matches when subtitles were included in the check. The [overlap ledger](REMAINING-CANDIDATE-OVERLAP.tsv) records the existing routes and replacement proposals in the original coverage clusters. During commissioning, compare reader questions against article text, review each proposed replacement for overlap, and verify its source and Dewey division.

## Preliminary review of the 4,800 roster

The [4,800 preliminary review](BATCH-04-PRELIMINARY-REVIEW.tsv) covers slots 601–800. Each row records a reader question, the closest existing entry, a proposed inbound route, and a source locator. All proposed routes exist in the source catalog, and the revised titles are unique under normalized title comparison.

| Dewey class | Planned slots | Provisional divisions |
| --- | ---: | ---: |
| 000 | 7 | 8 |
| 100 | 23 | 23 |
| 200 | 21 | 21 |
| 300 | 25 | 28 |
| 400 | 19 | 19 |
| 500 | 17 | 17 |
| 600 | 13 | 10 |
| 700 | 19 | 18 |
| 800 | 30 | 30 |
| 900 | 26 | 26 |
| Total | 200 | 200 |

The provisional schedule puts three health services scopes in 362 and the photographic captions scope in 070. These slots continue to serve their original health and arts coverage clusters. Review the assignments alongside the final article scopes at commissioning, including the education and migration topics flagged in the ledger. For focused literary readings, verify the named edition and passage before drafting.

## 4,800 source review

The [delivery ledger](BATCH-04-DELIVERY.tsv) records 200 new article paths and the final Dewey divisions for slots 601–800. The distribution matches the provisional divisions above. The commissioned Dualism entry uses the title *Dualism in philosophy of mind* to give the subject its context in search.

The source audit confirmed 200 unique article paths added over the 4,600 release, 200 inbound links from the planned articles, and 897 inline citation calls with bibliography records. All local links in the new articles resolve. The rendered directory, Explore, search, citations, and production routes remain release gates.

## 4,800 release review

The [production workflow](https://github.com/giodl73-repo/MAXIM/actions/runs/50264667775) deployed source commit `3ce72a0a7da24407939a84fc1807783f70d9c2f6`. The public build manifest matches that commit. The production audit counted 4,800 articles in the directory, Explore, and search index, all with inline citations.

## 5,000 source review

The [scope review](BATCH-05-PRELIMINARY-REVIEW.tsv) and [delivery ledger](BATCH-05-DELIVERY.tsv) record the 200 additions for slots 801–1000. The source audit matched all 200 paths to new articles over the 4,800 release and checked local links, the planned inbound link for each article, and 700 citation calls against the bibliography registry.

| Dewey class | Planned | Delivered |
| --- | ---: | ---: |
| 000 | 7 | 8 |
| 100 | 23 | 22 |
| 200 | 21 | 20 |
| 300 | 25 | 34 |
| 400 | 19 | 16 |
| 500 | 17 | 17 |
| 600 | 13 | 15 |
| 700 | 19 | 17 |
| 800 | 30 | 30 |
| 900 | 26 | 21 |
| Total | 200 | 200 |

Delivered divisions reflect the final scope of each article. For example, accessible exhibition design is classified in 069, language policy in 306, and ports and hinterlands in 387. The delivery ledger preserves those assignments alongside the scope review. The rendered directory, Explore, search, citations, and public routes remain release gates.
