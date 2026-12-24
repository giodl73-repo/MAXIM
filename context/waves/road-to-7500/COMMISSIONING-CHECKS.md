# How the 500 guides were checked

Start with the [reader’s routes](PLAN.md) or the [coverage report](COVERAGE-AT-7500.md). This note follows the five editorial roles used in the planning review on 23 December 2026. Finding numbers refer to that review. The checks describe local delivery. Publication and observation of an independent reader remain separate decisions.

## Reader Path Editor · findings 1–3

The [question ledger](CANDIDATES.tsv) retains the proposed and final title, a related guide from the earlier collection, a starting point and a next reading. The batch records add the scope decision, controlling source and evidence check. Join them by batch and slot, then use the article key and source identifier to find the locators. All 500 additions have an entrance from the earlier library. Those entrances span 303 distinct earlier guides.

An empty section in the catalog can have a good introduction elsewhere. The earlier [national bibliographies guide](../../../library-information-science/16-NATIONAL-BIBLIOGRAPHIES.md) explains the purpose of a national record. The [Māori primer](../../../library-information-science/A-SCHOOL-READER-IN-THE-NEW-ZEALAND-NATIONAL-BIBLIOGRAPHY.md) asks what the printer did that justified entry 111 for a book already described in entry 61. Another guide asks whether a [missing online serial](../../../library-information-science/AN-ONLINE-SERIAL-BESIDE-ITS-PRINTED-COUNTERPART.md) might still be present in a larger catalog.

The [five paths](PLAN.md) give each reader an earlier entrance, an ordered sequence, a question to try and a connection to another subject. Follow one letter from a ship to a sorting room, or move from the actors in a poem to the interpretation of documents.

## Sources and Citations Editor · findings 4–6

The original ten evidence briefs helped choose examples. All 500 guides now have source records. Their **1,869 inline calls** refer to 861 article–source pairs and 831 distinct bibliography records. The same work can support several claims or several guides. A displayed locator points to the part of a work used for that claim. A link check establishes where the reference leads. Access restrictions, changed editions and interruptions in an external service can still prevent a reader from retrieving it.

- [Reading a predicted sky at sea](../../../astronomy/READING-A-PREDICTED-SKY-AT-SEA.md) holds latitude and longitude fixed at 37° N and 45° W on 15 January 2025. Its three links preserve the times, position and date. The Hc column and row colors are predictions for those inputs. They establish nothing about visibility to an observer.
- The [history of a post office](../../../architecture/THE-SORTING-FLOOR-BEHIND-A-POST-OFFICE.md) uses the National Register description of Baxley’s lobby, boxes, workroom and sorting stations. The example letter takes one possible route. A separate museum case illustrates the other destinations a worker could choose.
- [The closing pair in a poem](../../../literature/THE-FINAL-PAIR-IN-WULF-AND-EADWACER.md) distinguishes a reading of the speaker’s situation from the wording of the text. Its companion [language lesson](../../../world-languages/TWO-PEOPLE-IN-AN-OLD-ENGLISH-POSSESSIVE.md) establishes that the possessive includes two people. Their identities remain open.

## Reference Integrity Auditor · findings 7–9

The first 7,000 paths and primary assignments stay fixed. The 500 new assignments were made individually. The [coverage report](COVERAGE-AT-7500.md) distinguishes assigned and individually assessed depth, names the remaining singleton and links to the review queue. The verifier considers all combinations of six proposed changes in memory. No hypothetical move contributes a guide to the total.

The comparison of finished articles covered 3,500,000 pairs with earlier guides and 124,750 pairs between additions. Shared phrases and vocabulary flag pairs for inspection. They cannot decide whether two explanations teach the same thing. The two readings of *Wulf and Eadwacer* are a deliberate pairing.

## Executable Evidence Auditor · findings 10–12

Use the locked build environment and the repository’s source, citation, browse, search and archive checks. The local edition is measured after generation. A successful local build grants no hosting or publication approval. Keep an unmodified navigation control when checking the effect of removing repeated indentation. Compare the article HTML, keyboard focus, narrow and wide layouts, and search behavior.

From the repository root, run the ledger check before the build. Supply both the generated site and the complete search export to repeat the rendered check. Choose output files in your working directory outside the checkout.

```powershell
python context/waves/road-to-7500/verify-plan.py --final
python tools/build-search.py --site site/MAXIM --output ../entries-7500.json
python context/waves/road-to-7500/verify-plan.py --final `
  --site site/MAXIM --search-entries ../entries-7500.json `
  --catalog ../catalog-7000.tsv --delivered-catalog ../catalog-7500.tsv
```

The final check compares paths with the full search export. For each addition it checks the page title, citation order, displayed locators, bibliography targets and links, citation returns, earlier entrance, module topic, return route and next reading. Ranked search and browser operation require the separate search and browser tests.

## Learner Advocate · findings 13–15

Try the [opening question](../../../astronomy/ONE-STAR-AND-A-CIRCLE-OF-POSSIBLE-POSITIONS.md) before reading the arithmetic. Predict the size of the circle at 75°. Then explain why [two crossings](../../../astronomy/TWO-SIGHTS-AND-TWO-POSSIBLE-CROSSINGS.md) can survive even perfect measurements. Browser checks can confirm that a control works. An independent reader would still need to explain the result in their own words to demonstrate understanding.

For a second exercise, compare how the same dual possessive supports two different reading tasks. For a silent music exercise, use the [four entrances in Boléro](../../../music-theory/THE-FIRST-FOUR-SOLOS-IN-RAVELS-BOLERO.md). A sequence of instrument names and melody labels lets the reader distinguish a change in sound from a change in tune without playing audio.
