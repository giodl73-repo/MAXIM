---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 08-BROADCAST.md or promote .proof/backfill/sources/journalism/proof-source/08-BROADCAST.source.md after review"
proof_original: "08-BROADCAST.md"
proof_repair_command: "proof backfill 08-BROADCAST.md --output-source .proof/backfill/sources/journalism/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:journalism:broadcast
kind: guide
module: journalism
section: journalism
title: Broadcast Journalism: Television News, Radio, Live Reporting, Chyrons
status: source-custody
source_custody: partial
current_path: journalism/08-BROADCAST.md
canonical_path: journalism/08-BROADCAST.md
backsource_ids: [proof-backfill:journalism:08-broadcast, git-history:journalism:08-broadcast]
concepts: [broadcast]
root_concepts: [broadcast]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Broadcast Journalism: Television News, Radio, Live Reporting, Chyrons

## The Big Picture

Broadcast journalism is news delivered through audio and video media — structurally constrained by time (30-second packages vs. 3,000-word print articles), distribution technology (spectrum licensing, satellite, cable, streaming), and the performance demands of on-camera or on-microphone presentation. The format shapes the journalism: broadcast favors the visual and emotional over the analytical; immediacy over depth; conflict and drama over process.

```
BROADCAST JOURNALISM ECOSYSTEM
================================

  ┌──────────────────────────────────────────────────────────────────────┐
  │                    BROADCAST JOURNALISM                              │
  │                                                                      │
  │  TELEVISION                   RADIO                 PODCAST          │
  │  ┌────────────────────┐   ┌──────────────────┐  ┌───────────────┐    │
  │  │ Nightly news       │   │ NPR/public radio  │  │ Long-form     │  │
  │  │ Cable 24-hour      │   │ AM talk radio     │  │ Narrative     │  │
  │  │ Local news         │   │ Drive-time formats│  │ Series       │  │
  │  │ News magazines     │   │ Streaming radio   │  │ Daily news   │  │
  │  └────────────────────┘   └──────────────────┘  └───────────────┘  │
  │           │                        │                     │          │
  │           ▼                        ▼                     ▼          │
  │  CONSTRAINTS:              CONSTRAINTS:          CONSTRAINTS:       │
  │  Visual requirement        Audio-only             No broadcast       │
  │  Time compression          Sound bites            license required   │
  │  Live performance          Drive formats          No time limit      │
  │  Nielsen ratings           Ratings metrics        Download model     │
  └──────────────────────────────────────────────────────────────────────┘

  BROADCAST vs. PRINT COMPARISON:
  ┌──────────────────────────────────┬──────────────────────────────────┐
  │  BROADCAST                       │  PRINT / DIGITAL TEXT            │
  │  Time-compressed (30s–3 min)     │  No length constraint            │
  │  Emotional/visual bias           │  Analytical depth possible       │
  │  Linear (must watch in order)    │  Scannable; non-linear           │
  │  Hard deadline (live slot)       │  Flexible publication timing     │
  │  Presenter as brand anchor       │  Byline as brand, not performance│
  │  Difficult to correct live       │  Corrections appended immediately│
  │  FCC-licensed (US broadcast)     │  No licensing requirement        │
  └──────────────────────────────────┴──────────────────────────────────┘
```

---

## Television News Structure

Broadcast copy is written for listeners. Reading a script aloud helps catch sentences that are hard to follow on first hearing [@journalism-uf-broadcast].

```
TV NEWS PACKAGE ANATOMY
========================

  THE NIGHTLY NEWS RUNDOWN:
  ┌──────────────────────────────────────────────────────────────────┐
  │  TEASE (10–15s):                                                 │
  │  Top story preview before commercial; creates urgency/retention  │
  │                                                                  │
  │  OPEN / ANCHOR INTRO:                                            │
  │  Anchor delivers 10–20s setup from desk; introduces package      │
  │                                                                  │
  │  PACKAGE (1:30–2:30):                                            │
  │  Main news story form — see below                                │
  │                                                                  │
  │  VO (Voice Over, 20–40s):                                        │
  │  Anchor reads copy over B-roll video; no correspondent field     │
  │   stand-up; quick story form                                     │
  │                                                                  │
  │  VO/SOT (Voice Over / Sound On Tape, 30–60s):                    │
  │  Anchor VO + embedded sound bite from interview; no stand-up     │
  │                                                                  │
  │  LIVE SHOT:                                                      │
  │  Correspondent live at scene; two-way with anchor                │
  │  Problem: Scene often static hours after event; reporter on      │
  │   street where nothing is happening = performance of presence    │
  └──────────────────────────────────────────────────────────────────┘

  PACKAGE STRUCTURE (the core TV story form):
  ┌──────────────────────────────────────────────────────────────────┐
  │                                                                  │
  │  ANCHOR TAG-IN (10–15s)                                          │
  │  "John Smith reports from Washington..."                         │
  │             │                                                    │
  │             ▼                                                    │
  │  OPEN NATS (2–5s)                                                │
  │  Natural sound from scene establishes location/mood              │
  │             │                                                    │
  │             ▼                                                    │
  │  CORRESPONDENT NARRATION + B-ROLL (20–30s)                       │
  │  Voice-over; B-roll matches narration (not b-roll randomly)      │
  │             │                                                    │
  │             ▼                                                    │
  │  SOT #1 (15–25s)                                                 │
  │  Sound On Tape — interview bite; official or affected person     │
  │             │                                                    │
  │             ▼                                                    │
  │  NARRATION BRIDGE (10–20s)                                       │
  │  Context or development                                          │
  │             │                                                    │
  │             ▼                                                    │
  │  SOT #2 (10–20s)                                                 │
  │  Contrasting voice; reaction; expert                             │
  │             │                                                    │
  │             ▼                                                    │
  │  STAND-UP (15–25s)                                               │
  │  Correspondent on camera at scene; demonstrates proximity;       │
  │   often closing stand-up with "back to you" tag                  │
  │  Stand-up bridge: used mid-package to show something physical    │
  │             │                                                    │
  │             ▼                                                    │
  │  ANCHOR TAG-OUT / TWO-WAY (optional)                             │
  │  Anchor asks one or two follow-up questions live                 │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Chyrons and On-Screen Text

```
CHYRON SYSTEMS AND LOWER THIRDS
=================================

  TERMINOLOGY:
  ┌──────────────────────────────────────────────────────────────────┐
  │  CHYRON: Brand name → genericized to mean any on-screen text     │
  │  LOWER THIRD: Graphic element in lower third of screen           │
  │   (name + title identification)                                  │
  │  SUPER: Superimposed text over video                             │
  │  CRAWL / TICKER: Horizontal scrolling text across bottom         │
  │  BANNER HEADLINE: Full-width text typically at bottom or top     │
  └──────────────────────────────────────────────────────────────────┘

  LOWER THIRD STANDARDS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  NAME LINE: Person's name as they identify themselves            │
  │  TITLE LINE: Current role or context (not historical)            │
  │                                                                  │
  │  ACCURACY REQUIREMENTS:                                          │
  │  • Title must be current at time of interview                    │
  │  • Former officials: "Former [Title]" explicitly                 │
  │  • "Republican strategist" vs. "Republican consultant":          │
  │    active political alignment vs. paid advisory role             │
  │  • Misidentification = defamation risk                           │
  │                                                                  │
  │  NOTABLE FAILURES:                                               │
  │  CNN (2022): Lower third labeling issues on cable news panels    │
  │  Networks often mislabel party affiliation (R as D or vice versa │
  │   — corrections run but damage already done via screenshot)      │
  └──────────────────────────────────────────────────────────────────┘

  BREAKING NEWS CHYRONS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  PROBLEM: Breaking news chyrons often overstate certainty        │
  │   before information is confirmed                                │
  │   "SHOOTER DEAD" → shooter apprehended (not dead)                │
  │   "MULTIPLE FATALITIES" → number unknown initially               │
  │                                                                  │
  │  CABLE NEWS FAILURE MODE: Chyron becomes leading fact for        │
  │   viewers who catch partial broadcast; correction added later    │
  │   but chyron screenshot spreads on social media                  │
  │                                                                  │
  │  STANDARD: Chyron should match actual confirmed information;     │
  │   prefer "Reports of..." to definitive statement when unconfirmed│
  └──────────────────────────────────────────────────────────────────┘
```

---

## Live Reporting

```
LIVE SHOT MECHANICS AND ETHICS
================================

  TECHNICAL COMPONENTS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  IFB (Interruptible Foldback): Earpiece — producer/anchor        │
  │   can interrupt correspondent live; correspondent hears          │
  │   anchor intro and own delayed audio feed                        │
  │  MICROWAVE/SATELLITE UPLINK: Signal path from field to air       │
  │  STAND-UP POSITION: Location with visual context behind          │
  │   correspondent — courthouse, scene, landmark                    │
  └──────────────────────────────────────────────────────────────────┘

  LIVE SHOT PROBLEM: PRESENCE OVER SUBSTANCE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Classic scenario:                                               │
  │  Event occurred at 9 AM; live shot at 6 PM news                  │
  │  Scene is: empty parking lot, closed building                    │
  │  Correspondent provides no new information                       │
  │  Rationale: "Shows we have someone there"                        │
  │                                                                  │
  │  Critique: Live shot for presence rather than news value         │
  │   • Consumes slot that could hold verified new information       │
  │   • Creates illusion of journalism where information is static   │
  │   • Correspondent speaking confidently about things not known    │
  └──────────────────────────────────────────────────────────────────┘

  TWO-WAY ANCHOR/CORRESPONDENT:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Function: Extends package; anchor asks 1–2 questions            │
  │  Risk: Anchor may ask question correspondent cannot answer live  │
  │  Correspondents must pre-brief anchor on what they know and      │
  │   don't know — avoid speculating live to fill air time           │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Network vs. Cable News

```
NETWORK vs. CABLE NEWS MODEL
==============================

  NETWORK NEWS (ABC/CBS/NBC):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Half-hour evening news → 22 minutes of content                  │
  │  (8 minutes advertising at 30 minutes)                           │
  │  Appointment TV model: 6:30/7pm EST daily slot                   │
  │  Audience: Aging but large (6–9 million viewers per network)     │
  │  Economics: Still profitable via advertising; declining          │
  │  Format: Traditional editorial gatekeeping; tight story counts   │
  │  Average story length: 1:30–2:00 package; 20–40s VO              │
  └──────────────────────────────────────────────────────────────────┘

  CABLE NEWS (CNN/Fox News/MSNBC):
  ┌──────────────────────────────────────────────────────────────────┐
  │  24-hour cycle: Must fill every minute                           │
  │  Result: Repetition, panel discussion, prediction/analysis       │
  │  Breaking news mode: Continuous coverage with incomplete info    │
  │                                                                  │
  │  CABLE ECONOMICS:                                                │
  │  Revenue: Subscriber fees (cable bundle) + advertising           │
  │  Fox News revenue: ~$3B+/year (subscription fees dominant)       │
  │  CNN: Restructuring post-cord-cutting (bundle collapse)          │
  │                                                                  │
  │  PARTISAN DIFFERENTIATION:                                       │
  │  Fox News: Conservative audience; opinion-news blending          │
  │  MSNBC: Liberal audience; same blending                          │
  │  CNN: Attempted neutrality; declining ratings pre-2024           │
  │   restructuring; moving to streaming                             │
  │                                                                  │
  │  24-HOUR PROBLEM:                                                │
  │  Real news doesn't fill 24 hours daily                           │
  │  Solution: Analysts, pundits, speculation, repetition            │
  │  Result: Opinion content crowding out reported journalism        │
  └──────────────────────────────────────────────────────────────────┘

  RATINGS MEASUREMENT (NIELSEN):
  ┌──────────────────────────────────────────────────────────────────┐
  │  RATINGS: % of all TV households watching                        │
  │  SHARE: % of TVs in use watching (more useful for time slots)    │
  │  DEMO: 25–54 age demo commands advertising premium               │
  │  Cable sells on "Total Day" viewership averages                  │
  │  Nielsen PPM (Portable People Meter): passive metering           │
  │   replaced paper diaries; panel-based; streaming now measured    │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Radio Journalism

```
RADIO NEWS FORMATS
===================

  NPR / PUBLIC RADIO MODEL:
  ┌──────────────────────────────────────────────────────────────────┐
  │  MORNING EDITION (2 hours): ~500 affiliates; 13M listeners       │
  │  ALL THINGS CONSIDERED (2 hours): Evening drive                  │
  │  Format: Mix of 3-minute features, reporter two-ways,            │
  │   newscast headlines, extended interviews                        │
  │                                                                  │
  │  RADIO PACKAGE STRUCTURE:                                        │
  │  HOST INTRO (15–20s): Context setup                              │
  │  REPORTER NARRATION (30–45s): Facts and context                  │
  │  ACT #1 (15–25s): Interview bite — "actuality" in radio terms    │
  │  NARRATION BRIDGE (20–30s): Development                          │
  │  ACT #2 (15–25s): Second voice                                   │
  │  TAG / REPORTER CLOSE (15s): Reporter sign-off with byline       │
  │                                                                  │
  │  AUDIO-ONLY CONSIDERATIONS:                                      │
  │  Natural sound (nats) critical — establishes scene without       │
  │   visuals; radio nats do more work than TV nats                  │
  │  Clarity over complexity: one idea per sentence                  │
  │  Name and title on first reference — listener cannot scroll up   │
  └──────────────────────────────────────────────────────────────────┘

  AM TALK RADIO:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Rush Limbaugh model (1988–2021): Conservative opinion radio     │
  │   built national audience through syndication                    │
  │  Format: Extended host monologue + call-in + guest               │
  │  Distinction from journalism: This is commentary, not reporting  │
  │  Regulatory context: Fairness Doctrine repealed 1987 →           │
  │   partisan radio commercially viable                             │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Podcast Journalism

```
PODCAST AS JOURNALISM FORM
============================

  NARRATIVE PODCAST: "SERIAL" MODEL
  ┌──────────────────────────────────────────────────────────────────┐
  │  Serial (Sarah Koenig / This American Life, 2014):               │
  │  First season: reinvestigated 1999 murder conviction             │
  │  Format: Weekly episodes; 35–50 minutes; narrative arc           │
  │  Downloads: 500M+ in first year; defined the genre               │
  │  Journalistic approach: Documentary, not opinion; follow the     │
  │   evidence; report uncertainty explicitly                        │
  │                                                                  │
  │  DISTINGUISHING JOURNALISM FROM OPINION PODCAST:                 │
  │  Journalism podcast: Reports, interviews, documents, evidence    │
  │  Opinion podcast: Hosts discussing events without reporting      │
  │  Hybrid: Many "news" podcasts = pundits discussing headlines     │
  │   without original reporting                                     │
  └──────────────────────────────────────────────────────────────────┘

  DAILY NEWS PODCAST FORM:
  ┌──────────────────────────────────────────────────────────────────┐
  │  NYT "The Daily" (2017–): 20–30 minutes; M–F                     │
  │  Host interviews a NYT reporter about their beat story           │
  │  Format: Explainer + context + new reporting (sometimes)         │
  │  ~3M daily downloads; demonstrated podcast as daily habit        │
  │                                                                  │
  │  ECONOMIC MODEL:                                                 │
  │  Advertising (host-read ads command premium; 60–80 CPM)          │
  │  Subscription bundles (NYT bundled The Daily into subscription)  │
  │  Podcast networks: Spotify/iHeart/Audacy consolidation           │
  └──────────────────────────────────────────────────────────────────┘

  PODCAST vs. BROADCAST RADIO COMPARISON:
  ┌──────────────────────────────────────────────────────────────────┐
  │  PODCAST:                        BROADCAST RADIO:                │
  │  No regulatory licensing         FCC licensed (US)               │
  │  On-demand consumption           Appointment/drive-time          │
  │  Subscriber/advertiser model     Advertising primary             │
  │  No length constraint            Format-constrained              │
  │  Long-form viable                2–3 min story max               │
  │  Niche audience viable           Must hit mass market            │
  │  Discovery problem               Discovery via dial/station      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Broadcast Ethics

```
BROADCAST-SPECIFIC ETHICAL STANDARDS
======================================

  SOUND BITE SELECTION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Full interview may run 20–30 minutes                            │
  │  Broadcast: 20–25 seconds selected                               │
  │  RISK: Out-of-context selection changes meaning                  │
  │                                                                  │
  │  STANDARD: Sound bite must accurately represent speaker's view   │
  │  NOT acceptable: Editing within a single sentence (creates       │
  │   statement never made)                                          │
  │  NOT acceptable: Selecting bite that contradicts the main        │
  │   thrust of what the subject actually said                       │
  └──────────────────────────────────────────────────────────────────┘

  LIVE COVERAGE ERRORS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Breaking news is the highest-risk period for inaccuracy         │
  │  First reports almost always wrong in details                    │
  │                                                                  │
  │  BOSTON MARATHON BOMBING (2013):                                 │
  │  CNN, AP, Post incorrectly reported arrests                      │
  │  Root cause: Competitive pressure; unverified scanner traffic    │
  │  Post-mortem: Verification process bypassed under competition    │
  │                                                                  │
  │  BROADCAST LIVE ERROR PROBLEM:                                   │
  │  Live air is not correctable in real time                        │
  │  Anchor must interrupt own script to correct mid-broadcast       │
  │  Social media amplifies initial error before correction airs     │
  └──────────────────────────────────────────────────────────────────┘

  STAGING FOR BROADCAST:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Re-enactment: Prohibited without explicit labeling              │
  │  Walking shot: Reporter "walking" to camera setup — accepted     │
  │   as production convention                                       │
  │  Re-asking interview questions for camera coverage ("noddies")   │
  │   — accepted convention when disclosed to production team        │
  │  B-roll deception: Pairing archival footage with current story   │
  │   without disclosure — not acceptable                            │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Cross-References

- `03-REPORTING-WRITING.md` supplies the reporting base for scripts and live hits.
- `07-PHOTOJOURNALISM.md` connects still-image ethics to video evidence.
- `09-DIGITAL-JOURNALISM.md` shows how broadcast adapts to streaming and platforms.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Unconfirmed breaking news | Confirmed facts only, with explicit "reports of" or "unconfirmed" labels | Do not chase competitor airtime into false certainty. |
| Empty-scene live shot | Ask whether presence adds information or merely performs presence | Production value is not the same as journalistic value. |
| Outdated lower third | Immediate correction and "former" labeling where needed | Visual metadata can become a factual claim. |
| Overstated chyron | Hedge to current evidence and update in real time | Viewers often retain the chyron more than the spoken caveat. |
| Context-stripped sound bite | Compare bite to speaker's full position | Compression cannot invert meaning. |
| Live speculation by guest | Anchor pushback and explicit speculation label | Live format transfers correction burden to the host immediately. |
| Documentary re-enactment | In-frame "re-enactment" label and production disclosure | It must never masquerade as documentary footage. |
| Podcast reporting versus opinion | Segment labels and host disclosure | Downloads, starts, and listeners are different audience measures. |
| Ratings pressure | Treat ratings as scheduling input, not story-selection authority | Otherwise editorial judgment becomes advertiser capture. |

---

## Common Confusion Points

**The package length constraint drives the journalism failure modes.** A 2-minute package cannot carry the complexity a 3,000-word investigative article can. This is not laziness — it is structural. Broadcast's editorial compromises (oversimplification, false conflict, emotional framing) flow directly from time compression. Understanding this is understanding broadcast journalism.

**Live shots are performance, not journalism.** The presence of a reporter at a location is a production value, not a journalistic value. It signals the network has resources and investment. It rarely produces new information hours after the event. Treating the live shot as journalism confuses the form with the function.

**Cable news opinion shows are not news broadcasts.** Tucker Carlson, Rachel Maddow, and equivalents are opinion programs occupying the same channel as news broadcasts. The FCC does not regulate content of cable (only over-the-air broadcast). Viewers who do not distinguish news from opinion receive a distorted information product.

**Sound bite length did not always compress.** The average presidential candidate sound bite on US network news shrank from 43 seconds (1968) to 8 seconds (1988) and continued shrinking. This is a structural change in broadcast journalism — it did not begin with social media. Social media accelerated an existing trend.

**Podcast "downloads" and "listeners" are different metrics.** A download occurs when a device retrieves the file. A listener is a person who plays it. Download numbers overstate audience significantly. Industry moved to "starts" (pressed play) and "completions" (finished episode) as more meaningful metrics.
