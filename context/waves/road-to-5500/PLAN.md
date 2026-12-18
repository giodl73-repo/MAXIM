# Road to 5,500

The published baseline is the 5,000-entry release at
`c2256645725f9e9b0257b26794f15043d7ccd2ae`. Use the
[Dewey section audit](../dewey-section-audit/README.md) to identify subjects
to review. Confirm candidates against article scope and cross-links before
commissioning. Broad and provisional assignments make low counts inconclusive.

| Class | 5,100 | 5,200 | 5,300 | 5,400 | 5,500 | Add |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 000 | 5 | 5 | 5 | 5 | 10 | 30 |
| 100 | 0 | 0 | 0 | 45 | 0 | 45 |
| 200 | 0 | 0 | 0 | 35 | 0 | 35 |
| 300 | 25 | 20 | 5 | 15 | 20 | 85 |
| 400 | 0 | 0 | 50 | 0 | 0 | 50 |
| 500 | 0 | 10 | 0 | 0 | 25 | 35 |
| 600 | 0 | 65 | 0 | 0 | 0 | 65 |
| 700 | 0 | 0 | 0 | 0 | 35 | 35 |
| 800 | 0 | 0 | 40 | 0 | 0 | 40 |
| 900 | 70 | 0 | 0 | 0 | 10 | 80 |
| Total | 100 | 100 | 100 | 100 | 100 | 500 |

1. Regional histories and public institutions. Start with Oceania, Africa,
   Asia, and Latin America, and connect regional histories to the public
   institutions through which communities govern and preserve records.
2. Health, care, and infrastructure. Connect rehabilitation, palliative
   care, water, sanitation, and the systems that deliver services.
3. Languages and literary traditions. Pair linguistic overviews with
   literary introductions and existing close readings.
4. Philosophy, psychology, and religion. Start with the broad questions
   that readers need before moving into particular thinkers and practices.
5. Science, arts, and remaining regional gaps. Connect field observation
   and evidence, regional arts, and the strongest remaining history gaps.

Across the wave, budget 300 foundations, 150 major subtopics, and 50
focused cases. Keep each batch at 100 distinct new articles. Replace
candidates that substantially duplicate existing entries. Record the
reason, closest existing article, intended inbound link, primary source
or scholarly reference, and the final three-digit Dewey section.

Review reader orientation and navigation with the Reader Path Editor and
Learner Advocate. Use the Sources and Citations Editor and Reference
Integrity Auditor to check claim scope, citations, and historical framing.
Before release, verify the new paths, backlinks, bibliography records,
and the rendered directory, search and Explore counts.

The [first candidate list](BATCH-01-CANDIDATES.tsv) gives provisional
topics and Dewey sections for the 5,100 checkpoint.

The [commissioning ledger](BATCH-01-COMMISSIONING.tsv) records reader
questions, comparison articles, inbound links, and controlling sources
for the first Pacific topics. The [overlap scan](BATCH-01-OVERLAP.tsv)
is a title-based triage tool. It surfaced four existing articles that
were replaced in the candidate list. The
[delivery ledger](BATCH-01-DELIVERY.tsv) records source work in progress.
The 5,100 checkpoint requires the full batch and the production audit.

Run the source ledger check as articles are added:

    python tools/check-5500-delivery.py --batch 1

## 5,100 source review

The delivery ledger contains 100 distinct paths absent from the 5,000-entry
baseline. It records five information and museum articles, 25 social
science articles and 70 history articles. The source audit checked the
planned inbound links, article routes, Markdown links and 598 inline
citation calls. Existing articles were compared during drafting and several
candidate scopes were narrowed where MAXIM already covered the broader
topic. The production count, navigation and rendering remain release gates.

## 5,200 commissioning

The [candidate list](BATCH-02-CANDIDATES.tsv) assigns 100 slots to health
information, care access, environmental science, rehabilitation, palliative
care, clinical service organization, water supply and sanitation. The
[overlap scan](BATCH-02-OVERLAP.tsv) uses the 5,000 published articles and
all 100 first-batch drafts. Its title scores are leads for the article-scope
review. The [commissioning ledger](BATCH-02-COMMISSIONING.tsv) records the
reader question, relationship to existing coverage and source for each
article as it is commissioned.

The [5,200 delivery ledger](BATCH-02-DELIVERY.tsv) lists all 100 new paths.
The source check validated route recognition, inbound and outbound Markdown
links, and 473 citation calls. The batch adds five information articles,
20 social science articles, 10 science articles and 65 technology articles.
The rendered directory, search, Explore and production deployment still
require verification.

    python tools/check-5500-delivery.py --batch 2

## 5,400 commissioning

The [candidate list](BATCH-04-CANDIDATES.tsv) budgets 45 entries for philosophy and psychology, 35 for religion, 15 for social institutions and five for information and sources. Twelve religion slots cover Judaism. The [initial overlap scan](BATCH-04-OVERLAP.tsv) compares the original candidates against 5,300 entry titles. Revised candidates still require a scope check before drafting.

The [delivery ledger](BATCH-04-DELIVERY.tsv) lists the 100 new entries.
Source checks passed for their routes, links, and 308 inline citation calls.
Some assigned topics became focused entries after comparison with existing
coverage. The rendered audit and production deployment remain release gates.

## 5,500 commissioning

The [candidate list](BATCH-05-CANDIDATES.tsv) assigns 100 topics across
information and sources, social science, science, arts, and history.
An initial filename comparison identified two existing topics. The list
now assigns those slots to ecological legacies after forest disturbance
and Ethiopian rock-hewn church painting. Scope and source checks continue
as entries are drafted and added to the [delivery ledger](BATCH-05-DELIVERY.tsv).

## 5,500 source review

The delivery ledger lists all 100 new articles, with 10 information and
sources entries, 20 social science entries, 25 science entries, 35 arts
entries and 10 history entries. Source review checked article routes,
backlinks, Markdown links, and 302 inline citation calls. The rendered
coverage and public deployment remain release gates.
