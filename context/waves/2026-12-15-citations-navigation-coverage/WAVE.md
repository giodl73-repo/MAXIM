# MAXIM citation, navigation, and coverage plan

## Current status

The local rollout reached all 2,485 guides in the frozen inventory with at
least one inline citation per guide. The rebuilt directory and search index
cover the same inventory. The [rollout ledger](ROLLOUT.md) records the checks,
the claim reviews still open, and the public deployment status.

## Starting point

MAXIM can render Markdown footnotes and citations from a shared CSL JSON
bibliography. The [authoring guide](../../../docs/citations.md) demonstrates both
with the Raft paper. The MkDocs build completed with link warnings, and the
citation tests passed. The renderer lives in MDKIT and MAXIM carries a copy so
its build can run from its own checkout. The first fixture passed web and print
checks before the article rollout began.

The [quality registry](../../gold/REGISTRY.md) remains the source of record for
Gold certification. Track progress under this plan by guide, with the reviewed
claims, checked examples, reader tasks, and open findings recorded.

## Sequence and acceptance

| Step | Work | Evidence to advance |
| --- | --- | --- |
| 1. Qualify the citation workflow | Review the MAXIM and MDKIT changes together. Render the Raft example on the website and in a representative print export using the shared bibliography. | Record the source revisions, tool versions, commands, and outputs. Check the inline marker, printed locator, and bibliography entry. On the web, use the keyboard to follow the citation to the source and return to the claim. Exercise an unknown key and a duplicate ID. |
| 2. Run a 26-guide pilot | Select two guides per section. Choose one common entry point and one with consequential, technical, or fast-changing claims. Include guides with existing references, different citation needs, and runnable examples where applicable. | Publish the sample and reasons for selection before editing. All 26 guides have review records. Record elapsed editorial effort, reusable sources, claim corrections, unresolved findings, and any necessary tooling changes. Use the sample to size the rollout. |
| 3. Roll citations out by module | Start with high-consequence and frequently used guides. Reuse verified bibliography records. Cite figures, formulas, standards, historical attributions, and claims readers may act on at the point of use. Correct, qualify, or remove unsupported claims. | Reconcile an explicit source-guide inventory with review records. Every article has a recorded outcome, including guides whose role is purely navigational. Rebuild the site and check the changed guide's derived source artifacts where applicable. |
| 4. Make every published guide reachable | Give each module a clear entry point and a complete guide list. Link reading paths to prerequisites and useful next steps. Start with AI Engineering's entry point and check the public Explore search as well as the sidebar and module pages. | Reconcile published guide routes against reachable browse links and distinct guide routes in the search index. Test desktop and mobile reader tasks from the homepage using browse, search, and a direct link. |
| 5. Fill content gaps | Refresh AI Engineering, build a worked path through privacy and data governance, and deepen art-history reading paths. Use the audit and reader tasks to rank later additions. | Each addition answers a stated reader question, has verified sources, states its scope and prerequisites, and is reachable from the relevant module. Test one reader task and any runnable example. |

Small entry-point or broken-link fixes discovered during citation review can
ship with that guide's changes. The full navigation inventory follows the
citation rollout. Freeze the source-guide denominator at each reporting
checkpoint and record additions and retirements so coverage stays comparable.

## Review record for each guide

- Record the guide path, revision, review date, and why the guide was selected.
- Record who assembled the sources and citations and who independently checked
  the claims against them. Track the evidence check as open until it is complete.
- Record each consequential claim reviewed, the source and locator, and the
  outcome. Check that the source supports the claim's scope, units, population,
  date, or version as applicable. Preserve material disagreement between sources.
- Record any runnable example's command, versions, environment, expected
  behavior, and observed result. Report unavailable execution evidence as open.
- Record a reader task and the result. A useful task asks the reader to choose,
  explain, or apply something using the guide.
- Keep counts for guides reviewed, guides cleared, and open findings. Hold
  publication of affected changes when a consequential claim is unsupported or
  a required example lacks reproducible evidence.

## Review against MAXIM's roles

This is a plan review against the repository's role definitions. Execution
evidence belongs in the guide records and release checks as work proceeds.

| Role | Finding and change made to the plan |
| --- | --- |
| [Reader Path Editor](../../../.roles/editorial/reader-path-editor.md) | Reconcile browse routes independently of search and test an unfamiliar reader's path through prerequisites, the guide, and the next step. Maintain a section-level map of where to write, deepen, or improve links. |
| [Sources and Citations Editor](../../../.roles/editorial/sources-and-citations-editor.md) | Assemble source records and precise locators, reuse the bibliography, and flag weak or missing evidence before handing the guide to the auditor. |
| [Reference Integrity Auditor](../../../.roles/parliament/reference-integrity-auditor.md) | Independently check whether the cited passage supports the exact claim, scope, and confidence. Record corrections and unresolved findings for the publication decision. |
| [Executable Evidence Auditor](../../../.roles/parliament/executable-evidence-auditor.md) | A successful HTML build leaves print behavior and runnable examples unverified. Capture exact commands, tool versions, observed outcomes, and negative cases. Qualify the print example before the citation pilot. |
| [Learner Advocate](../../../.roles/stakeholders/learner-advocate.md) | A reader should be able to use the guide before opening a reference. Keep prerequisite context and one usable example in the guide. Test a reader decision and the keyboard path to the source and back. |

The reader roles favor short paths through the material. The integrity and
evidence roles require the conditions needed to trust or reproduce it. Keep
those conditions next to the claim or example and move background detail
into a reference or footnote. Record disputed interpretations in the guide
review when shortening the text would change its meaning.

## First milestone evidence

- MAXIM base revision `6d04a80cd3c705cfc6af4102f617a8121cb11e88` with the
  local citation changes. The previously built MkDocs fixture was checked
  with Playwright 1.58.2 in headless Chromium at 1,280 and 390 CSS pixels.
  Enter activated the inline citation, footnote, and both return links.
- Pandoc 3.9 ran
  `pandoc docs/citations.md --citeproc --bibliography=.mkdocs/references.json --standalone -o raft-print.html`.
  The print output showed the author, year, and section 5 locator and the full
  Raft reference. Chromium rendered the checked HTML to an A4 PDF.
- The MDKIT tests cover rejection of duplicate IDs and unknown keys.
- The [26-guide pilot inventory](PILOT.md) records the selected articles and
  what each pair tests. All 26 guides have draft revisions and are in review.
  Independent checks, reader tasks, and outstanding claims are still open.
- Within the existing navigation, the AI Engineering sidebar item now
  opens the module overview. The corpus-wide browse and search audit remains
  part of step 4.

## Pilot render and navigation baseline

- The citation check rendered all 26 pilot guides through the configured
  MkDocs Markdown pipeline. Across the articles, 49 distinct bibliography
  records resolved to reference entries.
- PROOF's cold-cache repeat-compile regression is covered in MDKIT. The fix
  protects existing MDPORT JSON from being overwritten by raw Markdown on
  a successful no-op.
- A local MkDocs build from the earlier citation fixture had 2,485 rendered
  numbered guide routes. Distinct paths in the MkDocs search index matched
  all 2,485. A breadth-first crawl from the homepage following local HTML
  links reached 661 of those routes, leaving 1,824 outside the browse graph.
  The crawl resolves relative links against the referring page and ignores
  fragments and off-site links. It does not exercise the Explore client.
  Recheck both paths on the final build.

## Guide directory and worked governance example

- The MkDocs **Guides** tab now generates an alphabetical module directory from
  the included numbered guide files. Module lists link to the existing guide
  routes, and guide pages link back to the module list. Browse and Explore
  search use the same numbered-guide predicate.
- The full local MkDocs build rendered 242 module lists covering all 2,485
  numbered guide routes. The homepage linked to the directory, the lists
  covered the full rendered guide route set, and the MkDocs search index
  covered the same set. The local Explore build used the Rust 1.95.0 release
  binary and wasm-bindgen 0.2.127 and produced 42,268 guide and heading entries.
  Chromium at 1,280 and 390 CSS pixels followed the directory to the Agents
  guide, followed the return link, and opened the guide directly. At each
  width Explore also ran a real WASM search for `rust ownership` and
  returned a working guide URL under `/MAXIM/`. Deployment is unverified.
- The [data governance walkthrough](../../../docs/data-governance-walkthrough.md)
  connects privacy, secure design, and cloud data platforms through an internal
  reporting example. A local SQLite exercise for the fictional data verified
  deduplication, deletion, retry, restoration from a pre-deletion snapshot,
  and replay before serving. The rendered example shows both framework
  references and the recovery exercise.

## Rollout and art-history paths

- The [rollout ledger](ROLLOUT.md) records the frozen published route
  inventory and the first four guide drafts outside the pilot. The Applied
  Statistics module now has sourced drafts for each of its six guides.
- The [art-history reading paths](../../../docs/art-history-reading-paths.md)
  pair three object records with their local contexts in Tang China, Ilkhanid
  Iran, and the Edo court of Benin. The page rendered four references, and
  the target section anchors were verified in the full local build.

## Database Systems and DOI imports

- The [rollout ledger](ROLLOUT.md) records ten Database Systems drafts.
  The fresh full MkDocs build had the same 2,485 numbered routes as the
  baseline. All are linked through Guides and present in the MkDocs search
  index. Fourteen more guides had generated citations than in the baseline,
  bringing the count to 40. No route was added or removed, and no baseline
  guide lost its citations.
- MDKIT's DOI importer retrieved draft CSL JSON metadata for
  `10.1257/aeri.20210236` and rejected a duplicate DOI in MAXIM's bibliography
  before lookup. Reviewers can use the command to prepare a record while
  keeping editorial judgment and precise locators in the guide review.

## AI Engineering entry point refresh

The [AI Engineering overview](../../../ai-engineering/00-OVERVIEW.md#provider-landscape)
now compares developer APIs, managed cloud APIs, and self-hosted inference
by deployment and data handling. Its document assistant exercise routes
readers to evaluation, retrieval, or serving costs according to the problem
they need to solve. All three new reference entries and all three reading
links resolved in MkDocs Markdown rendering. The AI Engineering backfill
passed ten literal round trips, eleven MDCROP views, and FLETCH registry
validation with zero findings. The reader exercise still needs an external
reader check. The Agents guide has pinned execution evidence for its local
ReAct and static-breakpoint examples, plus checks for several standard-library
examples. The [pilot log](PILOT.md) records versions, assertions, and remaining
examples under review.

## Published navigation checkpoint

On 2026-12-15, the GitHub Pages homepage under `/MAXIM/` returned HTTP 200.
The guide-directory route `/MAXIM/guides/` returned HTTP 404. The local
directory and search checks do not establish public availability.

## Coverage map for the named gaps

| Area | Reader question | Current route | Open check |
| --- | --- | --- | --- |
| AI Engineering | How should I choose and evaluate a deployment for an internal document assistant? | [Provider landscape and worked choice](../../../ai-engineering/00-OVERVIEW.md#provider-landscape) link deployment, evaluation, retrieval, and serving cost. | Have a reader distinguish a missing passage from an unsupported answer. Review and run the remaining Agents examples. |
| Privacy and data governance | How can I preserve a useful aggregate while controlling access and honoring deletion after a restore? | [Worked reporting and recovery example](../../../docs/data-governance-walkthrough.md), now linked from [privacy](../../../law/03-PRIVACY-DATA.md), [secure design](../../../security-engineering/02-SECURE-DESIGN.md), and [data platforms](../../../cloud-architecture/07-DATA-PLATFORMS.md). | Have a reader explain which copies are rebuilt or cleared before the report can run again. |
| Art History | What can a museum record establish about an object and its later history? | [Tang China, Ilkhanid Iran, and Edo court of Benin reading paths](../../../docs/art-history-reading-paths.md) reached from the [methods guide](../../../art-history/00-OVERVIEW.md#reading-across-regions-and-periods). | Have a reader distinguish an attribution, a later restoration, and a documented ownership event. |
