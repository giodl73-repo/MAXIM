# Citation pilot inventory

The 26 guides below were selected before article edits. Each section contributes
one entry guide and one guide with a substantial technical, historical, or
time-sensitive claim to verify. Entry guides were chosen from section landing
pages. All 26 guides have evidence drafts in review. None have been cleared.

| Section | Entry guide | Technical or consequential guide | What the pair tests |
| --- | --- | --- | --- |
| Computing & Software | [AI Engineering overview](../../../ai-engineering/00-OVERVIEW.md) | [Agent engineering](../../../ai-engineering/04-AGENTS.md) | Tool ecosystem freshness and version-dependent examples |
| Mathematics & Physics | [Mathematics overview](../../../mathematics/00-OVERVIEW.md) | [Limit theorems](../../../probability-statistics/03-LIMIT-THEOREMS.md) | Survey citations and precise theorem assumptions |
| Mechanics | [Mechanical engineering overview](../../../mechanical/00-OVERVIEW.md) | [Geometric optics](../../../optics/01-GEOMETRIC-OPTICS.md) | Model assumptions, sign conventions, and equations |
| Technology | [Semiconductor manufacturing overview](../../../semiconductor-manufacturing/00-OVERVIEW.md) | [Lithography](../../../semiconductor-manufacturing/02-LITHOGRAPHY.md) | Industry terminology, resolution formulas, and dated capability claims |
| Life Sciences | [Biology overview](../../../biology/00-OVERVIEW.md) | [Sequencing technology](../../../genomics/01-SEQUENCING-TECH.md) | Broad concept sourcing and platform-dependent performance figures |
| Earth & Space | [Geology overview](../../../geology/00-OVERVIEW.md) | [Plate tectonics](../../../geology/05-PLATE-TECTONICS.md) | Foundational explanatory evidence and geologic measurements |
| History & Ideas | [History of science overview](../../../history-of-science/00-OVERVIEW.md) | [Scientific Revolution](../../../history-of-science/03-SCIENTIFIC-REVOLUTION.md) | Historical attribution and contested periodization |
| Social Sciences | [Applied statistics overview](../../../statistics-applied/00-OVERVIEW.md) | [Quasi-experimental design](../../../statistics-applied/03-QUASI-EXPERIMENTAL.md) | Empirical generalizations and causal identification assumptions |
| Language & Communication | [Linguistics overview](../../../linguistics/00-OVERVIEW.md) | [Gutenberg and movable type](../../../typography/02-GUTENBERG-MOVEABLE-TYPE.md) | Survey sources and geographically bounded invention claims |
| Arts & Culture | [Art history overview](../../../art-history/00-OVERVIEW.md) | [Film chemistry](../../../photography/02-FILM-CHEMISTRY.md) | Canon scope and technical explanations of photographic processes |
| Material Culture | [Papermaking overview](../../../papermaking/00-OVERVIEW.md) | [Glass science](../../../glassmaking/01-GLASS-SCIENCE.md) | Materials history, definitions, and property ranges |
| Natural World | [Ornithology overview](../../../ornithology/00-OVERVIEW.md) | [Avian evolution](../../../ornithology/01-AVIAN-EVOLUTION.md) | Classification and competing evolutionary interpretations |
| People | [Computing pioneers overview](../../../computing-pioneers/00-OVERVIEW.md) | [Early computers](../../../computing-pioneers/03-EARLY-COMPUTERS.md) | Biographical attributions and qualified claims of priority |

## Per-guide evidence

Record source revision, review date, elapsed time, evidence assembler,
independent checker, claim and passage locator, corrections, open findings,
example verification where applicable, and a reader task with its outcome.
Report guides queued, in review, and cleared separately.

## Applied Statistics overview

- **Status:** in review. Evidence assembled by Codex on 2026-12-15 from the
  working draft based on `6d04a80c`. Independent claim review and an external
  reader task remain open.
- **Estimands:** added the five attributes and distinguished those attributes
  from the five event-handling strategies in the diagram. [ICH E9(R1), Appendix A.3.2–A.3.3](https://www.fda.gov/media/108698/download).
- **P-values:** corrected the tail-area definition and removed the unconditional
  ranking of effect sizes over p-values. The reader now gets a decision rule
  based on effect size, uncertainty, and practical importance. [ASA statement, principles 1–2 and 5](https://www.amstat.org/Asa/Files/pdfs/p-valuestatement.pdf).
- **Replication:** replaced the field-wide estimate with the specified study
  sample, two criteria, and their different outcomes. [Open Science Collaboration, abstract](https://pubmed.ncbi.nlm.nih.gov/26315443/).
- **Analysis flexibility and power:** replaced the invented generic multiplier
  and the unbounded power claims with a scoped simulation result and an
  explanation of how selection can exaggerate effects. [Simmons et al., table 1](https://www2.psych.ubc.ca/~schaller/528Readings/SimmonsNelsonSimonsohn2011.pdf) and [Gelman and Carlin](https://journals.sagepub.com/doi/10.1177/1745691614551642).
- **Reader task:** ask why 36% and 47% can both appear in the same replication
  report. A reader should identify the significance and interval-coverage
  criteria and recognize that both percentages apply to the selected studies.
- **Causal identification:** sourced the causal hierarchy and replaced the
  blanket testability claim with the distinction between checking treatment
  overlap and justifying an assumption about unmeasured confounding. [Pearl, §2](https://ftp.cs.ucla.edu/pub/stat_ser/r481.pdf) and [Hernán and Robins, ch. 3](https://miguelhernan.org/whatifbook).
- **Source artifacts:** regenerated the module on the MAXIM base revision
  with the local source edit. PROOF reported six successful round trips,
  MDCROP validated seven views, and FLETCH reported no findings. The
  backfill runner now selects the `mdcrop` binary explicitly.
- **Open claims:** audit the remaining terminology about Fisher and
  Neyman–Pearson before clearing the guide.

## Gutenberg and Movable Type

- **Status:** in review. Evidence assembled by Codex on 2026-12-15 from the
  working draft based on `6d04a80c`. Independent claim review and an external
  reader task remain open.
- **Jikji:** replaced the attribution to a Goryeo court commission with the
  place, date, and cast-metal process documented by the colophon. Scoped the
  oldest-book claim to known surviving copies. [Bibliothèque nationale de France](https://www.bnf.fr/en/jikji-treasure-world-printing).
- **Gutenberg:** scoped the claim to large-format typographic printing in
  fifteenth-century Europe and kept earlier East Asian printing in the
  timeline and decision table. [Library of Congress](https://guides.loc.gov/gutenberg).
- **Reader task:** ask what the colophon establishes and why that differs from
  the European milestone associated with Gutenberg. The reader should be able
  to find a source for each answer from the opening or decision table.
- **Source artifacts:** PROOF reported eleven successful round trips.
  MDCROP and FLETCH validation completed. Both bibliography records render
  in MAXIM and their keys survive in the regenerated PROOF and MDPORT source.
- **Open claims:** verify the Bi Sheng and Wang Zhen accounts, the estimates
  of surviving Bibles and European book production, and explanations offered
  for the adoption of different printing processes before clearing the guide.

## Mathematics overview and Limit Theorems

- **Status:** both in review. Evidence assembled by Codex on 2026-12-15
  against `6d04a80c`. Separate claim checks remain open.
- **Mathematics overview:** stated compactness, orientation, and the degree
  of the form in the generalized Stokes example. Reader task: identify what
  is integrated on the manifold and what is integrated on its boundary.
  [MIT OpenCourseWare, theorem 34.4](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec08.pdf).
- **Limit Theorems:** made the positive-variance assumption explicit, named
  the continuity theorem used in the proof, and corrected the third absolute
  moment to be centered. The numerical example bounds absolute CDF error
  for a specified summand law. Reader task: calculate that bound for equally
  likely −1 and +1 summands at n = 100, then explain why it gives no 5%
  relative accuracy guarantee in a rare tail. [Knill, chapter 2](https://people.math.harvard.edu/~knill/books/KnillProbability.pdf) · [Shevtsova, theorem 2](https://arxiv.org/abs/1111.6554).
- **Open checks:** audit the overview's broader cross-field claims and the
  probability guide's stable-law conditions, delta method, and concentration
  sections. Test both reader tasks with a reader.

## Geology overview and Plate Tectonics

- **Status:** both in review. Evidence assembled by Codex on 2026-12-15
  against `6d04a80c`. Separate claim checks remain open.
- **Geology overview:** distinguished Wegener's evidence for continental
  motion from the later ocean-floor evidence. Reader task: explain what
  the two groups of observations establish. [USGS, Developing the theory](https://pubs.usgs.gov/gip/dynamic/developing.html).
- **Plate Tectonics:** sourced Hess's 1962 publication and the independent
  contribution of Lawrence Morley, and distinguished the roughly 50 mm/yr
  Pacific–North America rate from slip on an individual fault segment.
  Reader task: explain why one cannot apply 50 mm/yr to each segment of the
  San Andreas Fault. [USGS, Hess](https://pubs.usgs.gov/gip/dynamic/HHH.html) · [USGS, magnetic stripes](https://pubs.usgs.gov/gip/dynamic/stripes.html) · [USGS, San Andreas boundary](https://www.usgs.gov/programs/earthquake-hazards/science/back-future-san-andreas-fault) · [USGS, fault strands](https://www.usgs.gov/publications/earthquake-geology-and-paleoseismology-major-strands-san-andreas-fault-system).
- **Open checks:** review the overview's geologic timescale and the tectonics
  guide's velocity table, hotspot examples, and other regional numbers.
  Test both reader tasks with a reader.

## Mechanical Engineering overview and Geometric Optics

- **Status:** both in review. Evidence assembled by Codex on 2026-12-15
  against `6d04a80c`. Separate claim checks and reader tasks remain open.
- **Mechanical Engineering overview:** stated the absolute-temperature and
  two-reservoir assumptions behind Carnot efficiency, corrected the statement
  about isolated-system entropy change, and specified where the Bernoulli
  expression is constant. Reader task: explain why two points in a pipe with
  appreciable friction require an energy balance that accounts for losses.
  [OpenStax, thermodynamics summary](https://openstax.org/books/university-physics-volume-2/pages/4-summary) · [OpenStax, Bernoulli’s equation](https://openstax.org/books/university-physics-volume-1/pages/14-6-bernoullis-equation).
- **Geometric Optics:** separated refractive index from material density,
  distinguished the critical angle from angles above it, explained the
  evanescent field, and documented scope and sign convention for the
  thin-lens equation. Reader task: calculate the critical angle from glass
  to air and explain what remains in the air above that angle.
  [OpenStax, optics](https://openstax.org/books/university-physics-volume-3/pages/index) · [MIT, evanescent waves](https://ocw.mit.edu/courses/6-974-fundamentals-of-photonics-quantum-electronics-spring-2006/fafcb9e36b7749f4eeb099d666bdf70a_electr_wav_inter.pdf#page=17).
- **Matrix evidence:** corrected the plane and spherical interface matrices
  to use the same ray coordinates, and limited the focal-distance formulas to
  equal input and output indices and nonzero `C`. Exact rational arithmetic
  reproduced the 200 mm and 40 mm telescope result, with `C = 0` and angular
  magnification −5. For a spherical interface from index 1 to 1.5 with
  a 50 mm radius, the lower row is `(-1/150, 2/3)` in millimeter units.
  MkDocs Markdown rendering produced three links to the shared bibliography
  entry. [Steck, chapter 2, problems 2.7–2.9](https://atomoptics-nas.uoregon.edu/~dsteck/teaching/optics/optics-notes.pdf#page=47).
- **Refractive-index evidence:** checked the air, water, and diamond
  values and conditions against OpenStax table A19. Identified the two
  optical glasses by SCHOTT grade and labeled their 587.6 nm catalog
  indices as relative to air. Kept the silicon value at 1550 nm with
  its optical-model source and labeled it as rounded. All seven citation
  calls resolved to five bibliography entries.
- **Energy and continuum evidence:** corrected the closed-system balance
  to use total energy and the steady-flow balance to apply mass flow to
  all three specific-energy terms. With a 1.0 kJ/kg enthalpy drop and a
  20 m/s inlet speed, the adiabatic nozzle example gives 49 m/s. Replaced
  the fixed feature-size cutoff with Knudsen-number examples. At a 70 nm
  mean free path, 1 μm and 100 μm channels give 0.07 and 0.0007,
  respectively. CPython 3.12 reproduced these values and MkDocs Markdown
  rendering resolved the three source entries. [MIT, §2.5](https://web.mit.edu/16.unified/www/SPRING/thermodynamics/notes/node18.html) · [Wilkerson, PDF p. 18](https://ntrs.nasa.gov/api/citations/19710005312/downloads/19710005312.pdf#page=18) · [Baglin, slide 8](https://indico.cern.ch/event/817381/contributions/3412303/attachments/1835910/3182346/Vacuum_Systems-_V_Baglin_-_CAS_at_ESI_-_2019.pdf#page=8).
- **Open checks:** obtain separate claim review and reader feedback.

## Semiconductor Manufacturing overview and Lithography

- **Status:** both in review. Evidence assembled by Codex on 2026-12-15
  against `6d04a80c`. Separate claim checks and reader tasks remain open.
- **Semiconductor Manufacturing overview:** replaced an unsupported
  physical-dimension estimate with a distinction between process labels and
  measured performance or density. Reader task: identify a meaningful metric
  for comparing two process generations for a specific design.
  [Intel, process technology naming](https://www.intel.com/content/www/us/en/support/articles/000097598/processors.html).
- **Lithography:** sourced the Rayleigh relation, corrected the high-NA
  scanner model to EXE:5000, and distinguished source power from power at the
  wafer. Reader task: explain why a 13.5 nm wavelength, an 8 nm scanner
  resolution, and a 2 nm process label can appear in the same guide.
  [ASML, Rayleigh criterion](https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion) · [ASML, making EUV](https://www.asml.com/en/company/stories/2022/making-euv-lab-to-fab) · [ASML, EXE:5000](https://www.asml.com/products/euv-lithography-systems/twinscan-exe-5000).
- **Open checks:** verify the other scanner specifications, cost claims,
  vendor-specific layer counts, process timelines, and yield examples.

## History of Science overview and Scientific Revolution

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Overview:** scoped Kuhn's incommensurability claim and distinguished
  imperfect translation from an inability to compare theories. Reader task:
  explain how scientists can weigh shared criteria differently.
  [Stanford Encyclopedia of Philosophy, §2](https://plato.stanford.edu/entries/incommensurability/).
- **Scientific Revolution:** qualified the publication dates as the guide's
  framing, attributed the preface to Osiander, and corrected the claim that
  Galileo's observations proved Copernicanism. Reader task: identify which
  arrangement the phases of Venus rule out, and why Tycho's survives that test.
  [Library of Congress, The Heavens](https://www.loc.gov/exhibits/world/heavens.html) · [Library of Congress, Principia](https://www.loc.gov/item/28020872/) · [Stanford Encyclopedia of Philosophy, Copernicus](https://plato.stanford.edu/archives/spr2026/entries/copernicus/) · [University of Oxford, phases of Venus](https://www.cabinet.ox.ac.uk/phases-venus-1610-23).
- **Open checks:** audit dates in the timeline, claims about Galileo's trial,
  and the overview's accounts of Lakatos, Feyerabend, and Merton.

## Art History overview and Film Chemistry

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Overview:** sourced Nochlin's account of institutions and made the
  European and Mediterranean timeline's scope explicit. Reader task:
  use the regional chronology to pick two contemporaneous objects from
  different regions and explain one difference in their contexts.
  [Nochlin, original essay](https://writing.upenn.edu/library/Nochlin-Linda_Why-Have-There-Been-No-Great-Women-Artists.pdf) · [The Met, Heilbrunn Timeline](https://www.metmuseum.org/essays/timeline-of-art-history).
- **Film Chemistry:** separated stopping from fixing, balanced the net
  ionic equation, and directed readers to process-specific fixing and washing
  durations. Reader task: explain which silver compound fixing removes and
  why stopping development leaves the negative light sensitive.
  [Kodak, module 15](https://www.kodak.com/content/products-brochures/Film/Processing-KODAK-Motion-Picture-Films-Module-15.pdf#page=17) · [EPA, photographic processing guidance](https://www.epa.gov/sites/default/files/2015-11/documents/photo-processing_guidance_1981.pdf#page=30).
- **Open checks:** audit the overview's other methodological attributions
  and the photography guide's latent-image and color-process sections.

## Linguistics overview

- **Status:** in review. Evidence assembled by Codex against `6d04a80c`.
  Independent checks and a reader task are pending.
- Credited Bally and Sechehaye's assembly of the posthumous *Course*. Scoped
  Shieber's Swiss German result to what the argument establishes. Reader task:
  state the limit on context-free grammars that the cross-serial example
  demonstrates and the classification it leaves open.
  [Oxford University Press, Saussure](https://academic.oup.com/edited-volume/61882/chapter-abstract/547715415) · [Shieber, 1985](https://www.eecs.harvard.edu/~shieber/Biblio/Papers/shieber85.pdf).
- **Open checks:** audit the guide's presentation of linguistic universals,
  language acquisition, and the Sapir–Whorf spectrum.

## Computing Pioneers overview and Early Computers

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Overview:** described the calculation in Lovelace's published Note G
  while distinguishing it from an execution on a completed engine.
  Reader task: identify the inputs and intermediate operations in the note.
  [Lovelace, Note G](https://onepagepapers.com/lovelace-note-g/read/).
- **Early Computers:** distinguished reporting an architecture, running a
  program in writable electronic memory, and delivering a commercial
  machine. Put the Ferranti Mark I and UNIVAC I on the same timeline.
  Reader task: explain why those criteria yield different priority claims.
  [Computer History Museum, computers timeline](https://www.computerhistory.org/timeline/computers/) · [IEEE, Manchester Baby milestone](https://ethw.org/Milestones:Small_Scale_Experimental_Machine).
- **Open checks:** review other priority claims, biographical attributions,
  and the patent discussion against its decision and the historical record.

## Papermaking overview and Glass Science

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Papermaking:** distinguished lignin removal from mechanical fiber separation
  and replaced unscoped yield percentages with a definition and the conditions
  that affect the comparison. Reader task: explain why two mills' yield
  percentages are comparable only if their measurement basis matches.
  [EPA, paper making and recycling](https://archive.epa.gov/wastes/conserve/materials/paper/web/html/papermaking.html).
- **Glass Science:** explained differential cooling and residual stress, and
  separated the glass transition from the temperature needed for a particular
  forming operation. Reader task: explain why a thicker piece of the same glass
  may need a different annealing schedule. [Corning Museum of Glass](https://info.cmog.org/frequently-asked-questions).
- **Open checks:** verify example viscosity values, composition-specific
  property ranges, and the paper guide's material and grade statistics.

## Ornithology overview and Avian Evolution

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Overview:** replaced inconsistent uses of “ratites” and a fixed count of
  flight losses with the paleognath taxonomy and the inference from tinamous.
  Reader task: explain why a flightless grouping can leave out descendants
  of its common ancestor. [Harshman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2533212/).
- **Avian Evolution:** distinguished evidence for early Cenozoic radiation from
  the more specific forest-loss hypothesis and qualified dispersal claims.
  Reader task: identify which part of the forest-loss account is an inference
  about survival. [Field et al.](https://pubmed.ncbi.nlm.nih.gov/29804807/).
- **Open checks:** reconcile the older diagram labels, dates, and counts with
  evidence for particular clades and fossil placements.

## Quasi-Experimental Methods

- **Status:** in review. Evidence assembled by Codex against `6d04a80c`.
  Independent checks and a reader task are pending.
- Reframed pre-treatment trend checks as diagnostics. Recorded the risk of
  low power and the consequences of choosing analyses based on pre-tests.
  Reader task: explain why similar pre-treatment outcomes cannot rule out a
  group-specific change at adoption. [Roth, 2022](https://www.aeaweb.org/articles?id=10.1257/aeri.20210236).
- **Open checks:** verify example specifications and the scope of claims about
  event studies, instruments, and synthetic control.

## Biology overview and Sequencing Technology

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks and reader tasks are pending.
- **Biology:** defined one boundary between cellular organizational categories
  and separated it from organism cell count. Reader task: explain how an
  organism can be both unicellular and eukaryotic. [OpenStax, Prokaryotic Cells](https://openstax.org/books/biology-2e/pages/4-2-prokaryotic-cells).
- **Sequencing:** distinguished a predicted error probability for a base call
  from the fraction of reads with zero errors. Reader task: explain why 90%
  of bases above Q30 and 90% of reads without errors are different statements.
  [Illumina, Understanding Quality Scores](https://www.illumina.com/documents/products/technotes/technote_understanding_quality_scores.pdf).
- **Open checks:** verify figures in the overview and dated platform-specific
  accuracy and throughput comparisons in the sequencing guide.

## AI Engineering overview and Agents

- **Status:** both in review. Evidence assembled by Codex against
  `6d04a80c`. Independent checks, example execution, and reader tasks are pending.
- **Overview:** defined the workflow–agent choice by control over the next step
  and grounded the design recommendation in evaluating the simpler option.
  Reader task: choose a design for a fixed approval path and explain what would
  justify a model-chosen next step. [Anthropic, Building Effective AI Agents](https://www.anthropic.com/research/building-effective-agents).
- **Provider and deployment refresh:** replaced model rankings and price
  snapshots with a deployment comparison. Checked the OpenAI API training
  default and retention distinction, the scope of Microsoft's terms for
  models sold by Azure, and the license and limitations fields in model cards.
  Added a worked reader task with answerable, missing, and misleading evidence
  cases. The task asks the reader to distinguish retrieval from answer errors.
  [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data) ·
  [Microsoft Foundry model data privacy](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) ·
  [Hugging Face model cards](https://huggingface.co/docs/hub/model-cards).
- **Agents:** documented the MCP host/client/server boundary and LangGraph's
  static breakpoint versus dynamic interrupt distinction. Reader task: explain
  why a side effect before a dynamic interrupt must be safe on replay.
  [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/architecture) · [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts).
- **Open checks:** independent review, external reader tasks, and the Agents
  guide's runnable examples and package versions in pinned environments.

The static-breakpoint example now runs without a model or an email service.
Executed the Python fence from the guide with CPython 3.12.10,
`langgraph==1.0.3`, `langgraph-checkpoint==3.0.1`, and
`langchain-core==1.9.5`. Assertions confirmed that the draft was available
and the simulated send was pending at the breakpoint. Resuming with the
same thread ID completed the simulated send and left no pending node.
The basic ReAct graph now uses a scripted local glossary lookup. The Python
fence asserted dispatch, matching tool-call ID, final answer, and termination.
Both examples passed together on the versions above with
`langgraph-prebuilt==1.0.2`. Version 1.0.13 of that package failed to import
`ToolNode` with LangGraph 1.0.3. Other Agents examples remain under review.

Executed the two trajectory fences together on CPython 3.12.10. The glossary
fixture passed with the expected tool and argument and failed with a different
argument. Additional checks rejected a missing repeated call, an argument
check for a tool that never ran, and a missing key whose expected value was
`None`.

Executed the prompt-chaining and parallelization fences independently on
CPython 3.12.10. The routing example verified billing, technical support,
and clarification for an unknown intent. The asynchronous example verified
that all three local stand-ins contributed their results to the same output.
The parallel example illustrates result collection, with no latency benchmark.

Replaced the orchestrator pseudocode with a runnable glossary fixture.
CPython 3.12.10 executed the fence directly. Additional assertions checked
that both workers received the collected facts, that the second worker
could run while the first was waiting, and that assembly preserved the
definition and boundary order. A failed collection propagated to the
caller before either worker could run. The fixed local plan verifies
execution order and result assembly.

Executed the local guardrails fence on CPython 3.12.10. It accepted a
glossary lookup, recognized reordered JSON arguments as the same call,
required controller confirmation for publishing, and stopped at the
step limit. Separate assertions rejected an unregistered tool and
confirmation embedded in tool arguments. Neither rejection spent a
step. This fixture checks authorization decisions without dispatching a
tool or measuring model context usage.

Revised the prompt-injection section to explain the role of structured
tool results and place authorization at the application boundary.
The public-document summary task asks readers to scope the available
tools and check observed actions. MkDocs Markdown rendering resolved
all three OWASP locators to one bibliography entry. This is a source
and rendering check. The reader task remains open.

Executed the evaluator–optimizer fence on CPython 3.12.10. The checklist
accepted a corrected draft, returned unresolved feedback when the review
budget ran out, accepted an already valid draft without revising it, and
rejected a zero review budget. The fixture verifies review control flow.

Executed the tool-error fence on CPython 3.12.10. It returned structured
results for success, invalid input, and timeout without exposing exception
text. A separate assertion cancelled a running asynchronous tool and
confirmed that cancellation reached the calling task.

Executed the episodic-memory fence on CPython 3.12.10 using fixed vectors.
Assertions covered empty retrieval, cosine ranking, first-in-first-out
eviction, and zero requested results. Separate checks rejected zero and
wrong-dimensional embeddings and confirmed that failed inserts preserved
the existing entries.

Executed the cost-monitoring fence on CPython 3.12.10. The example uses
configurable token rates, a fabricated response, and standard-library
dependencies. Assertions covered empty usage, accumulation across two
responses, tool-call counting, and the estimated charge. Latency is
described separately and is outside the example's assertions.

The revised fence measures successful model-request latency with
`perf_counter` and uses an injected clock for deterministic checks.
On CPython 3.12.10, two successful calls accumulated 0.75 seconds of
model-request time. A failed call propagated its exception and left the
success counters unchanged. The example distinguishes model requests from
end-to-end agent latency, which includes tool execution.

The inter-agent communication fence now runs with a local glossary worker
and a shared in-memory store. Executed on CPython 3.12.10, it verified the
task handoff, stored result, and missing-key behavior. Additional assertions
verified that two asynchronous writes to different keys preserved both values.

The AI Engineering overview now includes a synthetic reader exercise with
the corpus, retrieved passage, and assistant output for three runs. Its
answer key distinguishes a retrieval miss, an unsupported answer, and a
supported answer, and explains when abstention is correct. Local rendering
verified the exercise and both linked section anchors. Independent reader
validation remains open.

The data governance reader exercise now asks when a restored dashboard
can reopen. Its answer key traces deletion replay across raw events, the
deduplicated row, report output, and cached result. Local rendering checked
the exercise and both references. A synthetic count check confirmed the
correction from 241 to 240 and stability after a repeated deletion.
Independent reader validation remains open.

The art-history reading paths now include an answer key covering attribution,
later intervention, and documented transfer. The Met's three object records
were checked against the examples, and the answer-key citations rendered
against their shared bibliography entries. Independent reader validation
remains open.
