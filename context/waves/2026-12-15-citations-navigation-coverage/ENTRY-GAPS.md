# Standalone guide coverage review

The frozen publication inventory contains 2,485 numbered guides in 242
modules. All 2,485 source files are present locally. The tracker describes
the status of existing modules, so its completion marks cannot identify
reader questions that the inventory never included.

This first pass searched the numbered guide headings across the inventory
and checked the surrounding text for selected topics. The entries below
are proposals. The review has yet to cover every subject or possible
synonym.

| Priority | Proposed entry | Reader question and reason for a standalone guide | Existing starting points |
| --- | --- | --- | --- |
| 1 | Data contracts and schema changes | How can a producer change a field without breaking reports or consumers? A worked producer-to-consumer change would cover ownership, compatibility, validation, rollout, and recovery across tools. | [Cloud data platforms](../../../cloud-architecture/07-DATA-PLATFORMS.md), [Spark SQL](../../../query-languages/08-SPARKSQL.md), [migration data boundaries](../../../rust-interop-migration/10-DATABASES-FILES-SCHEMAS-AND-DATA-FORMATS.md) |
| 2 | Showing uncertainty on maps | How should a map distinguish a low estimate, a noisy estimate, and an area with no observations? A worked map comparison would connect uncertainty to the reader's interpretation. | [Thematic maps](../../../cartography/06-THEMATIC-MAPS.md), [cartographic design](../../../cartography/10-CARTOGRAPHIC-DESIGN.md) |
| 3 | Dataset documentation and handoff | What does a downstream team need to decide whether a dataset is fit for a new task? A worked handoff would connect collection choices, known gaps, dataset versions, and permitted uses. | [AI ethics](../../../ethics/08-AI-ETHICS.md), [data governance walkthrough](../../../docs/data-governance-walkthrough.md) |

Heat pumps, identity federation, accessibility, and digital preservation
already have entry points or substantial treatment. Inspect those guides
for depth and discoverability before proposing additional entries.

The recent AI release decision is an update to the
[existing evaluations entry](../../../ai-engineering/02-EVALS-HARNESS.md#worked-release-decision-for-a-document-assistant).

## Category-level gaps

The module directory groups the guides MAXIM already has. To test whether
an area needs its own category, look for a shared reader question and a
sequence of guides that readers would use together. This pass compared
module and guide titles with headings in adjacent subjects.

| Candidate category | What MAXIM has today | What a category would add |
| --- | --- | --- |
| Public administration and public finance | [Political institutions](../../../political-science/05-INSTITUTIONS.md), [infrastructure governance](../../../infrastructure-systems/09-GOVERNANCE.md), and [audit and controls](../../../accounting/09-AUDIT-AND-CONTROLS.md) cover related pieces. | A path from a policy decision to a budget, procurement, service delivery, and public accountability. Try one worked public-service example before adding a module. |
| Data engineering | [Cloud data platforms](../../../cloud-architecture/07-DATA-PLATFORMS.md), [query languages](../../../query-languages/STATUS.md), and [database systems](../../../database-systems/STATUS.md) provide the platform and tool foundations. | A route through ingestion, modeling, data contracts, quality checks, lineage, and backfills. Data contracts and schema changes is a first entry in that sequence. |
| Museum studies and collections practice | [The art market guide](../../../art-history/11-ART-MARKET.md) discusses the museum as a public institution. [Material culture](../../../social-history/07-MATERIAL-CULTURE.md) and [collection management](../../../library-information-science/07-COLLECTION-MANAGEMENT.md) provide related coverage. | A path through accession, object records, provenance research, storage, conservation decisions, and exhibition interpretation. The existing Art History exercises provide a starting object. |
| Disability studies and access | [Inclusive design](../../../human-computer-interaction/08-ACCESSIBILITY-INCLUSIVE-DESIGN.md) covers disability models in design. [Curriculum](../../../education/04-CURRICULUM.md) covers Universal Design for Learning. | A path through disability history, institutional barriers, independent living, and access in education, work, and public life. |

Industrial sustainability already includes [Sustainable Design and Circular
Economy](../../../industrial-design/07-SUSTAINABILITY.md). That area is a
candidate for better cross-links to waste and construction material, where
related guides already exist.

## First coverage wave

| Gap | Guide in review |
| --- | --- |
| Data contracts and schema changes | [Data Contracts and Schema Changes](../../../data-engineering/01-DATA-CONTRACTS.md) |
| Showing uncertainty on maps | [Showing Uncertainty on Maps](../../../cartography/11-MAP-UNCERTAINTY.md) |
| Dataset documentation and handoff | [Dataset Documentation and Handoff](../../../data-engineering/02-DATASET-HANDOFF.md) |
| Public administration and public finance | [Follow a Public Decision from Budget to Service](../../../public-administration/00-OVERVIEW.md) |
| Data engineering | [From Events to Published Tables](../../../data-engineering/00-OVERVIEW.md) |
| Museum studies and collections practice | [Museum Studies](../../../museum-studies/00-OVERVIEW.md) |
| Disability studies and access | [Disability Studies and Access](../../../disability-studies/00-OVERVIEW.md) |

The four category guides test the proposed scope with one worked case
each. Data Engineering also contains two of the standalone guides.
## Encyclopedia coverage

MAXIM covers subjects through entries written in guide style. An
overview gives a reader a first way into a subject. Coverage depends on
which concepts, institutions, and practices have enough treatment to
answer the reader's question.

| Subject | Concepts the first pass covers | Concepts to check across the encyclopedia |
| --- | --- | --- |
| Public administration and public finance | Budget authorization, contract commitments, service delivery, audit evidence | Revenue, appropriations, procurement, fiscal federalism, public debt, program evaluation |
| Data engineering | Event time, replay, schema compatibility, dataset documentation | Change data capture, dimensional modeling, orchestration, lineage, data quality, incremental processing |
| Museum studies | Object intake, ownership evidence, provenance records, exhibition labels | Accession and deaccession, preventive conservation, repatriation, exhibition interpretation |
| Disability studies | Institutional barriers, independent living, access across a service | Disability history and movements, disability models, normalcy, accommodations, education and employment |

Check each concept against existing entries before choosing where to
cover it. Link to substantial treatment, expand an entry that already
owns the topic, or create an entry for a distinct subject.

## Subject audit

This pass searched numbered entries by title, heading, and related terms,
then inspected nearby coverage. The decisions below apply to the material
found in that pass.

| Subject | Existing coverage | Coverage decision |
| --- | --- | --- |
| Public procurement | [Infrastructure governance](../../../infrastructure-systems/09-GOVERNANCE.md) discusses lifecycle costs and delivery models. The [public administration overview](../../../public-administration/00-OVERVIEW.md) follows a contract after it is awarded. | **New entry.** Follow a purchase from requirements and solicitation through evaluation, award, contract changes, and acceptance. |
| Survey sampling and nonresponse | [HCI research methods](../../../human-computer-interaction/06-RESEARCH-METHODS.md) treats recruitment and nonresponse in interface research. [Applied Statistics](../../../statistics-applied/00-OVERVIEW.md) emphasizes experiments and inference. | **New entry.** Explain the target population, sampling frame, selection, nonresponse, weighting, and what estimates can represent. |
| Change data capture | [T-SQL](../../../query-languages/03-TSQL.md) names it among platform features. [Data Engineering](../../../data-engineering/00-OVERVIEW.md) covers replay of retained events. | **New entry.** Explain snapshot-to-stream handoff, updates and deletes, checkpoints, and reconciliation with a source table. |
| Insurance and risk pooling | [Microfinance](../../../development-studies/06-MICROFINANCE.md) treats insurance in a development context. [Health policy](../../../public-health/08-HEALTH-POLICY.md) covers health insurance systems. | **New entry.** Explain risk pooling, premiums, deductibles, exclusions, adverse selection, and the distinction between individual and pooled losses. |
| Preventive conservation | [Pigment conservation](../../../pigments/10-CONSERVATION.md) explains light damage and material testing. [Archives and preservation](../../../library-information-science/06-ARCHIVES-AND-PRESERVATION.md) treats an adjacent preservation problem. | **New entry.** Compare how collection staff manage light, handling, storage, pests, and environmental risks across objects. |
| Disability rights movements | [Employment law](../../../law/06-EMPLOYMENT.md) covers selected U.S. workplace protections. [Disability Studies](../../../disability-studies/00-OVERVIEW.md) introduces independent living and service access. | **New entry.** Trace organizing, independent living, and changes to institutions through clearly identified historical cases and jurisdictions. |
| Repatriation and restitution | [The art market](../../../art-history/11-ART-MARKET.md) covers repatriation debates. [Archaeology](../../../anthropology/06-ARCHAEOLOGY.md) discusses NAGPRA, and [digital preservation](../../../oral-tradition/09-DIGITAL-PRESERVATION.md) covers digital repatriation. | **Connect existing coverage.** Add routes from Museum Studies before deciding whether a separate comparative entry is needed. |
| Electoral systems and demographic transition | [Comparative politics](../../../political-science/04-COMPARATIVE-POLITICS.md#section-1-electoral-systems) explains electoral systems, and [Demography](../../../demography/05-DEMOGRAPHIC-TRANSITION.md) has a dedicated entry on demographic transition. | **Already covered.** Both surfaced in the title-led scan and passed the follow-up check. |

## First expansion candidates from the Dewey map

| Area | Subject to investigate first | Existing coverage to build on |
| --- | --- | --- |
| Religion (200) | Buddhism as a distinct subject, with traditions, practice, institutions, and their spread | [Dharmic religions](../../../religious-studies/02-DHARMIC.md) provides a comparative starting point. |
| Literature (800) | Arabic literary traditions across periods, languages of publication, and genres | [World literature](../../../literature/06-WORLD-LITERATURE.md) has a qasida section. Check the rest of that entry and the author entries before setting scope. |
| Language (400) | Linguistic typology, including word order, alignment, and how cross-language samples support generalizations | Start from [syntax](../../../linguistics/03-SYNTAX.md) and [world languages](../../../world-languages/00-OVERVIEW.md), then test whether a comparative entry adds coverage. |
| Philosophy (100) | Philosophy of law, including legal validity, interpretation, and obligation | Check the [law overview](../../../law/00-OVERVIEW.md) and [ethics](../../../philosophy/05-ETHICS.md) before deciding between a new entry and an expansion. |
| Psychology (150) | Psychological measurement, including reliability, validity, and what a score supports | [Education assessment](../../../education/05-ASSESSMENT.md) covers psychometric concepts in testing. Check where a general treatment could extend it. |

Sign language already has a [Fingerspelling and Sign Language entry](../../../codes/06-FINGERSPELLING-SIGN.md), which the provisional map inherits from the Codes module. Review its Dewey assignment and depth before treating it as a missing language entry. Developmental psychology, learning theory, and phenomenology also have substantial adjacent coverage.

[Language revitalization](../../../oral-tradition/09-DIGITAL-PRESERVATION.md#language-revitalization-documentation-is-not-enough) already has substantial treatment under Oral Tradition. Add a route from Language coverage before considering a separate entry.

The [subject expansion plan](SUBJECT-EXPANSION-PLAN.md) turns these findings into six batches with coverage requirements for each subject.
