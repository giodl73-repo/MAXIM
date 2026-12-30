# MAXIM search relevance and passage discovery

Status: first review and local Explore pilot complete. Broader relevance improvement is open.

## Goal

Help readers reach a passage that answers the question on the first search or
after one optional choice. MAXIM owns its vocabulary, guide IDs, passage links,
and review decisions. Explore uses the local index and a compact local
vocabulary.

## Baseline

The real WASM replay covered 100 public questions against the published
10,000-guide index. The first five main results contained a confirmed guide for
19 questions. Including the two current subject cards raised that count to 23.
Catalog-only cards surfaced 20 known guides. Catalog cards with a strict
subject and the current cards as fallback restored 23 and changed three first
views. The counted guides came from prior judgments for 23 questions.

Of the other 77 questions, 31 gained a destination in the exploratory
catalog-only run. Those are the first review batch. The earlier depth audit also
showed separate cases of buried passages, wording misses, and questions with
only related material. The two audits can overlap, so retain their question IDs
when comparing them.

- 100-question catalog replay (local artifact, target/maxim-catalog-quality/README.md)
- Depth-50 audit (local artifact, target/maxim-depth-audit/README.md)
- Browser follow-up replay (local artifact, target/maxim-follow-up-reader/README.md)
- [31-question review queue](REVIEW-QUEUE.csv)

## 1. Judge the 31 new destinations

For each question, pool the current first five, current subject cards, and new
catalog destinations. Present the guides in URL order with variant names and
ranks hidden. Use the public question body when the title lacks necessary
context. Record the exact passage and what it answers, rather than assigning
credit from the guide title.

Mark each candidate as directly useful, related, or off topic. For a miss,
check up to 50 distinct results, then a short concept query and the relevant
modules. Record the most actionable diagnosis.

| Diagnosis | Evidence | Work item |
| --- | --- | --- |
| Wording mismatch | Short topic query or known alternate phrase finds a useful passage | Add a reviewed alias or contextual phrase |
| Ranking miss | The useful passage is retrieved but buried | Fix the passage boost, selected-subject preference, or result grouping |
| Ambiguity | Two plausible senses lead to different useful passages | Offer a choice between the named senses |
| Coverage candidate | The scoped check finds background or no directly useful passage | Add an editorial task with the question, searched modules, and nearest material |

Publish the adjudication and counts before changing ranking. Retain multiple
responsive passages where they exist so a later variant can earn credit for a
different valid result.

## 2. Create the reviewed linkage

Keep the existing subject catalog as the build input. Store a small reviewed
overlay in `catalog/`, keyed by stable MAXIM concept and guide IDs.

| Record | Minimum fields |
| --- | --- |
| Concept | Stable ID, preferred label, one-sentence scope, applicable modules |
| Alias | Normalized phrase, owning concept, optional context requirement, supporting evidence |
| Relationship | Source concept, type, target concept, rationale |
| Passage link | Guide source ID, published anchor, concept IDs, treatment, rationale, reviewed source revision and passage digest |

Start with `broader_than`, `narrower_than`, `related_to`, and `contrasts_with`.
Aliases resolve wording to a sense. Typed relationships supply nearby choices.
A comparison passage can carry both concept IDs, such as rip cutting and
crosscutting. Initial treatments are explanation, comparison, procedure,
troubleshooting, worked example, and article lookup.

Use the 31 adjudications to choose which links to author. Seed regression
fixtures from the known rip/cross-cut, test/validation split, double accidentals,
and dream-argument cases. Add explicit negative fixtures for film cross-cutting,
mechanical versus statistical degrees of freedom, and completeness versus
incompleteness. Use only the subgraph needed for the reviewed tasks.

Review state is proposed, reviewed, or stale. Build validation checks unique
IDs, resolvable relations, published anchors, and guide identity. A missing
anchor or changed passage digest returns the link to review. The published
lookup contains reviewed, current records.

## 3. Add bounded passage suggestions to Explore

Run the existing search with the literal question and selected controls. Resolve
reviewed aliases in parallel, preserving meaningful qualifiers and subject
context. Prefer local guide links that fit the chosen question type. In strict
subject mode, use an applicable published passage from that subject. With a
preferred subject, a reviewed association can lead to a useful passage filed
elsewhere and display its actual module.

| State | Condition | Action |
| --- | --- | --- |
| Search | Reader submits or changes controls | Run the plain query and resolve eligible aliases |
| Show passage | One clear sense has a current passage suited to the question | Offer a direct section link with a specific label |
| Offer choice | Several plausible senses have useful destinations | Offer up to two labeled choices and keep the question visible |
| Keep results | There is no clear mapping or suitable passage | Render the ordinary results and subject controls |
| Refine | Reader chooses a scope or sense | Carry forward the query and controls and resolve the chosen scope once |

Use direct concept-to-passage links first. A typed relationship can add one
nearby option. Group by guide ID and keep the best passage. Use the existing
suggestion area for the first trial and preserve the number of measured result
slots so a gain can be attributed to selection rather than extra screen space.

## 4. Replay and decide

1. Freeze the engine, 10,000-guide index, IDs, reviewed overlay, and scoring
   protocol. Use the original 100 as the development and regression bank.
2. Select another 100 previously unjudged public questions across the ten
   communities before using them to add vocabulary. Keep separate cohorts
   for default search and preassigned subject or question type. Score the
   pooled guides from each variant against the same judgments.
3. Compare current Explore with reviewed links enabled. Use the same five
   main results and up to two extra positions per variant. Report directly
   useful passage at rank one, in the measured first view, and after one
   actual browser click. Report wrong turns, task friction, choice use, and
   known gains and losses. Separate browser-script choices from reader sessions.
4. Measure cold bytes, startup and query time, and mobile layout on the same
   build. Verify keyboard use, valid section links, strict subject behavior,
   duplicate and stale link handling, and native/WASM consistency.

Advance the feature toward default use when the held-out set shows a net gain
in useful passages by the first view or one click, the known recovery cases
remain available, and the browser behavior and payload are acceptable. Prefer
a small reader check of suggestion selection before relying on click-based
results. Retain evidence in Charter Usage with the revision, corpus checksum,
choices, and adjudication.

## First checkpoint and pilot results

[REVIEW-QUEUE.csv](REVIEW-QUEUE.csv) records the 31 original questions whose
catalog-only cards introduced a destination relative to the current subject
cards and for which that replay had no reviewed guide reference. The queue now records the screening results, closest evidence, and ranks from
verbatim and shorter topic searches. A single reviewer found two useful
passages at depth, one underspecified question, 19 cases with related material,
and nine coverage candidates in the modules checked.

The pilot links ten concepts to nine reviewed passages in
[search-links.json](../../../catalog/search-links.json). The builder verifies
guide IDs, anchors and reviewed passage digests. A stale passage is excluded
from the lookup. The local Explore prototype uses the real published WASM and
the existing result positions for cards and follow-ups.

On 36 development questions, six existing section links were replaced by the
reviewed destination, and three questions changed cards. The PCA guide moved
from ninth in the depth audit to a first-view card. A browser control offered
two senses of degrees of freedom. Clicking the statistics sense surfaced the
reviewed statistics passage, and the local preview returned its anchor.

The fresh 100-question set was drawn from the fourth page of vote-ranked
public questions in the same ten communities. It was selected before authoring
the mappings. The pilot gave every question the same community-derived
preferred subject in both versions. All 100 first views and first follow-up
result lists were identical. The direct-link changes are development regression
wins. The small vocabulary did not improve the held-out sample.

The current Explore configuration continues as the default. The next
checkpoint is a reviewed concept batch based on repeated intent and vocabulary
patterns, with an independent sample for any broader release decision.

- Paired browser outcome table (local artifact, target/maxim-search-links/results.csv)
- Replay metrics (local artifact, target/maxim-search-links/metrics.json)
- Verified Charter Usage regression comparison (local artifact, target/maxim-search-links/usage-report.json)

## Statistics and woodworking holdout

A fresh set of 60 public questions, 30 per subject, was frozen before the
16-link expansion was authored. The compiler accepted all 25 reviewed links
in the expanded lookup. The paired Chromium replay ran the published WASM and
index with the same preferred subject in both variants. It clicked the first
offered follow-up in each variant.

The expansion changed five first views and three follow-up views. The main
result lists and follow-up choices stayed identical across the sample. A
single reviewer compared the changed sections with the wording of each question.

- The dovetail link surfaced the hand-cutting and fitting procedure as the
  primary section link. The baseline already offered it as the second card.
- The wood-movement link replaced an unrelated primary section and gave
  readers a general explanation. The baseline already offered a furniture
  example as a card.
- The green-wood link displaced the turning-specific drying procedure with
  general moisture background, including after the first follow-up.
- The mixed-effects link supplied background without addressing crossed
  versus nested effects or lme4 syntax. The dust-collection replacement
  left the PVC safety question unanswered.

The expansion stays in the local pilot. These results favor testing whether
the existing search can keep a passage that addresses the requested procedure
or comparison ahead of a general topic match. The scripted clicks measure
changes to offered results. Reader behavior would require a separate test.

- [Changed-query review](HOLDOUT-REVIEW.csv)
- Paired browser replay (local artifact, target/maxim-domain-link-pilot/browser-results.json)

## Search quality closeout

The final local pilot gives the ranked section link priority over automatic
graph matches. A reader who explicitly selects a meaning can still go straight
to its reviewed section. Automatic matches can continue to influence cards.

The guarded browser replay covered the same 60 public questions and 15
development questions. The green-wood drying procedure returned on both views. Two first views changed because the guard also suppressed automatic PCA links from the smaller baseline graph. All 60 first follow-ups kept their baseline primary section. The explicit
statistics sense still opened its reviewed section and reached the verified
anchor. The expanded lookup remains a local experiment and the production
Explore behavior has no change from this checkpoint.

- Guarded browser replay (local artifact, target/maxim-domain-link-pilot/browser-results-guarded.json)

## Replay against the current Explore engine

The combined trial ran the current master search worker and its compiled WASM
in Chromium for the same 60 frozen questions. Each search used the all-module
result list. A second search scoped to the chosen module and the guarded
graph supplied up to two additional cards from guides outside the first five
results. This run used no question-type selection and left the current title,
Dewey, and recovery code in place. It evaluated the worker outputs for the
combined candidate in a local harness.

The combined candidate added cards on 21 questions, with reviewed graph cards
on five. The hand-cut dovetail procedure was a direct hit. Other cards supplied
background, including general PCA, mixed effects, and dust collection. Broad
module matches also surfaced unrelated material. The combined candidate stays
experimental. [Combined replay](COMBINED-REPLAY.csv)
