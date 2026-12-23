# Road to 7,000

Add 500 encyclopedia articles in five batches of 100. The [section budget](SECTION-BUDGET.tsv) allocates all 500 slots across 84 Dewey sections. The [candidate ledger](CANDIDATES.tsv) names every proposed article, its module, and its starting reader route.

The [five-role review](../../../signals/roles/check/road-to-7000-roles-check-2026-12-22.md) informed the candidate ledger and [commissioning checks](COMMISSIONING-CHECKS.md). Confirm evidence, narrow scope where flagged, and reconcile final assignments before locking a batch.

| Priority | Sections | Slots |
| --- | ---: | ---: |
| No assigned article in the current catalog | 22 | 125 |
| One to three assigned articles | 60 | 355 |
| Further depth in ancient philosophy and world languages | 2 | 20 |
| Total | 84 | 500 |

The plan would move section coverage from 443 to 465 if all proposed assignments hold and the existing codes stay fixed. An unoccupied section can still be a subject readers can find elsewhere in MAXIM. For example, [Incunabula Copy Censuses](../../../library-information-science/22-INCUNABULA-COPY-CENSUSES.md) sits under 010 in the baseline, while the published section for incunabula is 093. Review its principal subject and use its coverage when deciding which additional questions deserve articles. Use the [OCLC Dewey summaries](https://www.oclc.org/content/dam/oclc/dewey/resources/summaries/deweysummaries.pdf) as the section reference and confirm exact codes during commissioning.

## Five batches

| Milestone | Slots by class | Reader coverage |
| --- | --- | --- |
| 6,600 | Language 55, literature 45 | Signed and Semitic language structures, regional usage, and literary traditions from Icelandic sagas to Tamil poetry and Indigenous American writing |
| 6,700 | Religion 50, social sciences 50 | Scriptural collections, ancient Mediterranean religion, worship and instruction, public finance, cooperatives, insurance, and adult and higher education |
| 6,800 | Information 40, philosophy 50, literature 10 | Library services and rare books, philosophical causation, syllogisms, ancient schools, and American and French essays |
| 6,900 | Arts and recreation 60, history and geography 40 | Drawing, photography, art collections, games and water sports, and histories of North Africa and Central Asia |
| 7,000 | Science 35, technology 35, literature 10, history and geography 20 | Foundational mechanics, chemistry and natural history, food and printing processes, classical poetry, and selected histories of the Americas |

## Local delivery progress

Batches 1 and 2 have **200 articles verified locally**. The first batch added 55 language and 45 literature articles ([commissioning](BATCH-01-COMMISSIONING.tsv), [delivery](BATCH-01-DELIVERY.tsv)). The second added 50 religion and 50 social science articles ([commissioning](BATCH-02-COMMISSIONING.tsv), [delivery](BATCH-02-DELIVERY.tsv)). They bring the local catalog to **6,700 articles and 453 occupied Dewey sections**, occupying ten sections that had zero entries in the baseline.

Batch 3 has **15 of 100 articles verified locally** ([commissioning](BATCH-03-COMMISSIONING.tsv), [delivery](BATCH-03-DELIVERY.tsv)). The local catalog now totals **6,715 articles and 456 occupied Dewey sections**. The remaining 285 articles are listed in the candidate ledger.

A focused MkDocs build verified all 215 added article pages, their inbound and browse links, the MAXIM search export, and 443 rendered citation calls. The publication build and integration of regenerated source-corpus artifacts are pending. The World Languages source-corpus workflow passed in an isolated checkout of the earlier, 35-article state.

## Class projection

| Dewey class | At 6,500 | Add | At 7,000 |
| --- | ---: | ---: | ---: |
| 000 Information and general works | 642 | 40 | 682 |
| 100 Philosophy and psychology | 524 | 50 | 574 |
| 200 Religion | 467 | 50 | 517 |
| 300 Social sciences | 763 | 50 | 813 |
| 400 Language | 498 | 55 | 553 |
| 500 Science | 831 | 35 | 866 |
| 600 Technology | 869 | 35 | 904 |
| 700 Arts and recreation | 613 | 60 | 673 |
| 800 Literature | 582 | 65 | 647 |
| 900 History and geography | 711 | 60 | 771 |
| **Total** | **6,500** | **500** | **7,000** |

## Commissioning

1. Check the planned reader question against article titles, aliases, overviews and neighboring codes. Record the closest article and the proposed article's distinct scope. For example, the existing [insurance risk pooling article](../../../finance/05-INSURANCE-RISK-POOLING.md) rules out a second general primer, though an article about mutual-insurer governance could fit the same section.
2. Give each cluster an entry point from an existing module overview or a related guide. Record a primary Dewey section, source with a usable locator, and inbound link for each confirmed candidate. For language and literary clusters, use language-specific sources and identifiable works or editions.
3. Review broad assignments whenever they obscure a proposed gap. Log reclassifications separately from new articles. When an existing article answers the proposed question, use that slot for a distinct reader question in the same section or record a change to the budget.
4. At each milestone, verify the new routes, browse links, citations and search entries, then rerun the coverage projection with delivered counts.

### Candidate ledger and classification

The candidate ledger uses the planned title as the initial question's scope. At commissioning, record the explicit question, nearest existing entry and scope difference, inbound route, prerequisites, evidence and locator, and final Dewey section. The automated filename screen found possible overlaps and captured them in the candidate ledger. Use a targeted read to clear each flagged match and check adjacent guides for every candidate. Record updates, browse changes, and code corrections in the review log. If a gap reflects an older assignment, record the existing path, current and proposed codes, and the reason for either retaining or moving it. Recompute the section baseline separately before crediting new sections to publication. Keep the section and class budgets visible when moving slots.

### Reader entry points

| Cluster | Existing entry point | First commissioning question |
| --- | --- | --- |
| Signed language structure | [World Languages](../../../world-languages/00-OVERVIEW.md) and [Sign Language Standardization](../../../linguistics/SIGN-LANGUAGE-STANDARDIZATION.md) | How can a change in handshape distinguish meanings in a named sign language? Introduce the components of a sign before comparing structures. |
| Biblical poetry and wisdom | [Religious Studies](../../../religious-studies/00-OVERVIEW.md) and [Parallelism in Biblical Poetry](../../../religious-studies/PARALLELISM-IN-BIBLICAL-POETRY.md) | How does the sequence of speeches in Job turn a question about suffering into a dispute? Introduce the book's structure and point readers to the existing treatment of poetic form. |
| Syllogistic reasoning | [Logic](../../../logic/00-OVERVIEW.md) | How do two categorical premises support a conclusion? Define the statement types and show one valid and one invalid inference before introducing figures and moods. |
| Analytical chemistry | [Chemistry](../../../chemistry/00-OVERVIEW.md) | How does a calibration curve turn a measured signal into a concentration? Introduce the measured quantity and units before matrix effects. |

### Sources and checks

The Sources and Citations Editor records the edition or version, stable identifier or publisher link, and locator for each material claim. The Reference Integrity Auditor checks that the passage supports the claim at the stated scope. For language examples, name the language, variety and register, and pair a reference grammar with an attributable example. For Indigenous literature, prioritize community or author editions and document nation, language, translator and publication context where relevant. For scripture, name the canon, translation and passage. For public institutions, name the jurisdiction and date.

Record inputs, assumptions, units where relevant, expected and observed results, and the verification procedure for worked examples. A syllogism needs its premises and a validity check. A calibration example needs standards, readings, a fitted model and a checked result within the stated range. Label illustrative data and identify the tool or source version when the result depends on it.

## Baseline

The count uses the 5,000 rows in the [section audit](../dewey-section-audit/README.md) and all 15 delivery ledgers from the 5,500, 6,000 and 6,500 waves. All 6,500 paths are unique and exist in the MAXIM checkout at `3d2e6eff1`. The baseline carries 2,433 module defaults and the earlier audit's provisional refinements.

DEWEY CLI `4a29b4b` reproduced the baseline class totals and the projection using [class additions](CLASS-ADDITIONS.tsv). The section counts use the same catalog rows grouped by their three-digit section. The baseline and projection correspond to the snapshot described in the [coverage report at 6,500](../road-to-6500/COVERAGE-AT-6500.md).

Run these commands from the MAXIM root with Python 3.10 or later and DEWEY on the path. The first command writes the class projection input into the current directory.

```sh
python context/waves/road-to-7000/verify-plan.py --catalog maxim-6500-baseline.tsv
dewey project maxim-6500-baseline.tsv context/waves/road-to-7000/CLASS-ADDITIONS.tsv
```
