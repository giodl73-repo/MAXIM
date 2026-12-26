# How to check the first wave

[Read the five paths](PLAN.md) · [Check the counts](COVERAGE-AT-8000.md) · [Find one of the 500 questions](CANDIDATES.tsv)

## Reader path editor

The five batches of 100 have entrances from 484 earlier guides. Each new guide links back to its entrance and forward to another guide. [Five main paths](READING-PATHS.tsv) start in the earlier collection and lead to questions that readers can try before turning the page. The [24 short paths](SHORT-PATHS.md) use the 120 route commissions once each. [History connections](HISTORY.md) work in both directions.

To inspect one assignment, start with the key in the [question ledger](CANDIDATES.tsv). Batch and slot locate its commissioning and delivery rows. The source rows use the key and bibliography identifier. For example, 081-5 is the fifth addition to 081, batch 1, slot 5. Compare [the two editions](../../../library-information-science/A-COMMA-AND-A-HEADING-IN-TWO-EDITIONS-OF-FRANKLIN.md) using the [source ledger](BATCH-01-SOURCES.tsv) and the [pilot evidence](../road-to-10000/BATCH-01-PILOT-REVIEW.md).

## Sources and citations editor

The wave has 1,127 inline calls, 652 article–source pairs and 624 distinct bibliography records. One record for Franklin already belonged to the earlier library. Every call supplies a locator. One work can support more than one claim.

An initial link check obtained 505 HTTP 200 responses. Of the remaining 119 requests, 75 returned 403, 34 returned 429, and ten failed or timed out. A follow-up located the text for 85 of those references and indexed passages for 34. The review also considered 17 HTTP 200 results that had little text or a weak match. One was a Belgian Chamber maintenance page. Together these checks left 40 references supported by indexed text.

The [second review](SOURCE-REVIEW.tsv) found full passages for 38 of the 40. They include catalogue descriptions, scans, copies of publisher PDFs and attributed reprints. Twenty records give a second address. The [Morgan Library’s third portrait](https://www.themorgan.org/collection/hours-of-catherine-of-cleves/231) and [Grinnell’s saron peking](https://omeka-s.grinnell.edu/s/MusicalInstruments/item/1218) still rely on indexed text. The review records what editors could read. An HTTP response alone does not establish accuracy or future access.

The reading paths also received an evidence check. In the [Ponce account](../../../historical-geography/TWO-PLANS-FOR-PALM-SUNDAY-IN-PONCE.md), the relevant time is the arrival of the mayor’s letter. The [Wyoming comparison](../../../historical-geography/THE-FIRST-RECORDED-BALLOT-BY-A-WOMAN-IN-WYOMING.md) asks about the earliest documented ballot in the surviving accounts. The sources cannot rule out an earlier ballot elsewhere.

- [A boy on a colliery payroll](../../../law/A-TEN-YEAR-OLD-IN-THE-RECORDS-OF-A-COAL-MINE.md) turns on the education exception in sections I and II of the 1860 Act. A general summary of the minimum age leaves out the evidence a schoolmaster could supply.
- [Timed entry at Arches](../../../public-administration/A-QUIETER-MORNING-AT-THE-ENTRANCE-TO-ARCHES.md) gives the two reported counts. Subtract 1,865 from 2,378. Dividing 513 by the initial 2,378 gives a drop of 21.57%. The source calls it 27%. Using the later denominator produces about 27.51%.
- The [Jelling memorial guide](../../../political-history/A-FAMILY-MEMORIAL-AND-A-ROYAL-CLAIM-AT-JELLING.md) prompted a correction to the [earlier runes guide](../../../epigraphy/05-RUNIC.md). Gorm commissioned the small stone. His son Harald commemorated his parents on the large one. The source and its translation are linked in both accounts.

## Reference integrity auditor

The 7,500 earlier paths and assignments remain fixed. The verifier reconstructs their catalog from the original 5,000-guide audit and 25 subsequent delivery ledgers and compares its digest with the previous export. It checks the [100 division budgets](DIVISIONS.tsv), the [42 inherited cases](INHERITED-SECTIONS.tsv), all 64 combinations of six proposed changes and the 500 new individual assignments.

Editors compared titles, questions and examples. A word and phrase comparison covered 3,750,000 pairs with older guides and 124,750 pairs within this wave. A high similarity score can mark a useful connection. The [collection lookup](../../../library-information-science/TWO-PLACES-TO-LOOK-UP-A-CAST-DIE.md) and [Suetonius’s scene](../../../literature/WHO-CROSSES-THE-RUBICON-BEFORE-CAESAR.md) use the same crossing for two different tasks. Two drafts tracing a Jerusalem pilgrimage at Lalibela asked essentially the same question. The regional case stayed and the Christian history slot became [a study of Pliny’s evidence](../../../religious-studies/AN-UNSIGNED-LIST-OF-CHRISTIANS-REACHES-PLINY.md).

The [Dewey schedules](https://www.oclc.org/en/dewey/resources.html) inform the principal-subject choices. Examples include [public administration of parks in 353.7](https://www.oclc.org/content/dam/oclc/webdewey/help/300.pdf#page=123), [shadow puppetry in 791.5](https://www.oclc.org/content/dam/oclc/webdewey/help/700.pdf#page=78), [Latin literary forms](https://www.oclc.org/content/dam/oclc/webdewey/help/800.pdf#page=17) and [Holocaust history in 940.53](https://www.oclc.org/content/dam/oclc/webdewey/help/900.pdf#page=21). The catalog records the first three digits. The question ledger preserves earlier proposals and the reasons for revised scope.

## Executable evidence auditor

Run the first check from the repository root. Use the locked build environment and a clean checkout for the site build. Choose unused output paths. The last command verifies titles, citation targets and returns, displayed locators, bibliography links, directory topics, entrances, next readings, reading paths and agreement with the entire search export.

```powershell
python context/waves/road-to-8000/verify-plan.py --final
python tools/build-site.py --site site/MAXIM
python tools/build-search.py --site site/MAXIM --output ../entries-8000.json
python context/waves/road-to-8000/verify-plan.py --final `
  --site site/MAXIM --search-entries ../entries-8000.json `
  --catalog ../catalog-7500.tsv --delivered-catalog ../catalog-8000.tsv
```

The [source regeneration procedure](../../../CLAUDE.md) covered 1,098 numbered guides in 77 modules. The follow-up comparison matched all 8,071 files in scope. Browser behavior, ranked search and the delivered archive have separate checks in the local edition.

## Learner advocate

Give a reader two slips for the [fourth guide](../../../library-information-science/A-READING-COURSE-THAT-TURNS-BACK-THIRTY-PAGES.md), marked **12, page 35** and **12, page 5**. Ask which comes first on the shelf and which comes first in the course. Then ask how an editor’s sequence changes the question a reader carries into the second biography. A correct answer to the ordering problem alone would leave the interpretive question open. Independent human comprehension testing remains outstanding.
