---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 05-INVESTIGATIVE.md or promote .proof/backfill/sources/journalism/proof-source/05-INVESTIGATIVE.source.md after review"
proof_original: "05-INVESTIGATIVE.md"
proof_repair_command: "proof backfill 05-INVESTIGATIVE.md --output-source .proof/backfill/sources/journalism/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:journalism:investigative
kind: guide
module: journalism
section: journalism
title: Investigative Journalism: Documents, Sources, Legal Exposure
status: source-custody
source_custody: partial
current_path: journalism/05-INVESTIGATIVE.md
canonical_path: journalism/05-INVESTIGATIVE.md
backsource_ids: [proof-backfill:journalism:05-investigative, git-history:journalism:05-investigative]
concepts: [investigative]
root_concepts: [investigative]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Investigative Journalism: Documents, Sources, Legal Exposure

## The Big Picture

Investigative journalism differs from beat reporting in time horizon, methodology, and risk. Beat reporting is reactive (news happens, reporter covers it); investigative journalism is proactive (reporter identifies a problem, builds the evidence case over months or years). The defining characteristic: the story would not have come to light without the journalist's effort.

```
INVESTIGATIVE vs. BEAT JOURNALISM
====================================

  BEAT JOURNALISM:             INVESTIGATIVE JOURNALISM:
  ┌──────────────────────────┐  ┌──────────────────────────────────┐
  │  News drives agenda      │  │  Reporter drives agenda          │
  │  Days to weeks per story │  │  Months to years per project     │
  │  Official sources primary│  │  Documents + sources + data      │
  │  Single reporter usually │  │  Team of reporters often         │
  │  Daily/weekly output     │  │  Single major publication        │
  │  Covers what happened    │  │  Reveals what was hidden         │
  └──────────────────────────┘  └──────────────────────────────────┘

  CLASSIC EXAMPLES:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Watergate (WashPost 1972–74): Followed money + sources          │
  │  Ida Tarbell/Standard Oil (1904): Document analysis              │
  │  Boston Globe/Catholic Church (2002): Source cultivation         │
  │   → basis for the film Spotlight                                 │
  │  Panama Papers (ICIJ 2016): Data analysis of 11.5M documents     │
  │  NYT/Weinstein (2017): Source cultivation over months            │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Document-First vs. Source-First Methodology

Records can help reporters test each part of an investigation by corroborating, challenging, or adding context to what sources say [@journalism-gijn-sources].

```
TWO INVESTIGATIVE STARTING POINTS
====================================

  DOCUMENT-FIRST INVESTIGATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Start with: Documents, data, public records                     │
  │  Build: Timeline and pattern from records                        │
  │  Then: Seek sources to explain what documents show               │
  │                                                                  │
  │  ADVANTAGES:                                                     │
  │  • Documents don't lie (though they can mislead)                 │
  │  • Evidence base exists before sources can deny                  │
  │  • Harder for subject to claim reporter was misled               │
  │  • Legal defensibility stronger (primary evidence)               │
  │                                                                  │
  │  EXAMPLE: Panama Papers — Received 11.5M documents first;        │
  │   analysis revealed patterns; then sought source interviews      │
  └──────────────────────────────────────────────────────────────────┘

  SOURCE-FIRST INVESTIGATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Start with: Tip or source with claims                           │
  │  Build: Document corroboration for source claims                 │
  │  Then: Source claims corroborated or contradicted by docs        │
  │                                                                  │
  │  ADVANTAGES:                                                     │
  │  • Source can direct you to the relevant documents               │
  │  • Source context explains what documents mean                   │
  │  • Can move faster when source has direct knowledge              │
  │                                                                  │
  │  RISKS:                                                          │
  │  • Source may be wrong, manipulating, or self-serving            │
  │  • Source becomes primary evidence → vulnerable to denial        │
  │  • "Woodstein" risk: Relying on Deep Throat without adequate     │
  │    documentary corroboration can expose the story to attack      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## FOIA/Records Strategy for Investigation

```
RECORDS REQUEST STRATEGY
=========================

  WHAT TO REQUEST FIRST:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Contract documents (procurement records)                      │
  │  ② Correspondence (emails, memos) — most revealing               │
  │  ③ Meeting minutes (who attended, what was decided)              │
  │  ④ Financial records (expenditures, payments)                    │
  │  ⑤ Complaints/investigations/audit reports                       │
  │  ⑥ Regulatory filings (especially for private companies)         │
  └──────────────────────────────────────────────────────────────────┘

  PARALLEL REQUEST STRATEGY:
  ┌──────────────────────────────────────────────────────────────────┐
  │  File requests to MULTIPLE agencies simultaneously               │
  │  Agency A may have email traffic that Agency B withholds         │
  │  Cross-referencing responses from multiple agencies reveals      │
  │   inconsistencies and fills gaps                                 │
  │                                                                  │
  │  EXAMPLE: Investigating a federal contract:                      │
  │  • Contracting agency: Award documents, correspondence           │
  │  • IG office: Audit reports, complaint investigations            │
  │  • GAO: Congressional studies                                    │
  │  • Inspector general database: Open investigations               │
  └──────────────────────────────────────────────────────────────────┘

  EXPEDITED PROCESSING (5 U.S.C. § 552(a)(6)(E)):
  ┌──────────────────────────────────────────────────────────────────┐
  │  Criteria: Information needed for urgent news purpose with       │
  │   widespread media interest; imminent threat to life/safety      │
  │  Rarely granted by agencies; appeal quickly if denied            │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Computer-Assisted Reporting (CAR) and Data Analysis

```
CAR METHODOLOGY
================

  DATA JOURNALISM APPLIED TO INVESTIGATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  CLASSIC CAR STORIES:                                            │
  │  Pulitzer 1989 (Philadelphia Inquirer, Donald Barlett/James      │
  │   Steele): Tax code analysis showed systematic inequality        │
  │  USA Today: Bridge safety database analysis                      │
  │  IRE (Investigative Reporters and Editors): Annual conf.         │
  │   shares methodology templates                                   │
  └──────────────────────────────────────────────────────────────────┘

  INVESTIGATION DATA WORKFLOW:
  ┌──────────────────────────────────────────────────────────────────┐
  │  1. Acquire database (FOIA, public download, scraping)           │
  │  2. Understand its structure (what fields, what time range)      │
  │  3. Document cleaning decisions (maintain audit log)             │
  │  4. Analyze: Group by entity; calculate totals/rates             │
  │  5. Look for anomalies: Outliers from the pattern                │
  │  6. Verify: Are anomalies errors or real?                        │
  │  7. Human story: Data point to people and places                 │
  │  8. Subject interview: Confront anomalies with subject           │
  └──────────────────────────────────────────────────────────────────┘

  WHAT COMPUTERS DO THAT REPORTERS ALONE CANNOT:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Process millions of records for pattern → impossible manually   │
  │  Cross-reference databases → find connections                    │
  │  Calculate rates across geography/time → context for numbers     │
  │  Create searchable database from documents (OCR + index)         │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Whistleblower Management

```
WORKING WITH WHISTLEBLOWERS
============================

  LEGAL PROTECTIONS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Federal:                                                        │
  │  Whistleblower Protection Act (1989): Federal employees          │
  │  Dodd-Frank (2010): Financial industry whistleblowers            │
  │  Sarbanes-Oxley (2002): Corporate fraud whistleblowers           │
  │  False Claims Act: Qui tam provisions — financial reward         │
  │                                                                  │
  │  BUT: No general source confidentiality protection in federal    │
  │   courts (Branzburg v. Hayes 1972)                               │
  │  AND: National security whistleblowers face Espionage Act risk   │
  │   regardless of public interest value (Snowden, Reality Winner)  │
  └──────────────────────────────────────────────────────────────────┘

  SECURE COMMUNICATIONS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  SecureDrop: Open-source submission platform (Tor-based)         │
  │   Used by NYT, Washington Post, The Guardian, many others        │
  │   Source metadata stripped; journalist cannot see IP address     │
  │                                                                  │
  │  Signal: End-to-end encrypted messaging; disappearing messages   │
  │   Good for: Text + voice; encrypted metadata in most cases       │
  │   Limitation: Requires phone number exchange                     │
  │                                                                  │
  │  General principle: Establish communication method BEFORE        │
  │   receiving sensitive documents; compartmentalize knowledge      │
  └──────────────────────────────────────────────────────────────────┘

  EVALUATING WHISTLEBLOWER CREDIBILITY:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Position: Can this person actually know what they claim?      │
  │  ② Motive: Disgruntled employee vs. genuine public interest?     │
  │  ③ Consistency: Story stays consistent under questioning?        │
  │  ④ Corroboration: Can documents back up their claims?            │
  │  ⑤ Specificity: Vague characterizations vs. specific details?    │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Chronology Building

```
CHRONOLOGY AS INVESTIGATIVE TOOL
===================================

  BUILD THE TIMELINE:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Every document, email, meeting, decision → place on timeline    │
  │  Who knew what and when → accountability established             │
  │  Gap analysis: What should be in the record but isn't?           │
  │                                                                  │
  │  EXAMPLE: Corporate cover-up investigation                       │
  │                                                                  │
  │  2015-03-15: Internal memo warns of safety risk                  │
  │  2015-04-02: VP signs memo acknowledging receipt                 │
  │  2015-06-10: External complaint received; logged                 │
  │  2015-07-01: Company denies all knowledge of safety issue        │
  │  (PUBLIC STATEMENT — contradicts internal memo)                  │
  │  2015-09-14: First lawsuit filed                                 │
  │  2016-01-03: Second internal memo discusses litigation risk      │
  │                                                                  │
  │  Pattern: April 2 signature + July 1 denial = potential fraud    │
  │  Story becomes: They knew, and they lied.                        │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Confronting the Subject

The subject interview is the final step before publication. It is not optional.

```
CONFRONTING THE SUBJECT
========================

  WHY IT'S REQUIRED:
  ┌──────────────────────────────────────────────────────────────────┐
  │  Fairness: Subject has right to respond to damaging claims       │
  │  Accuracy: Subject may have information that changes the story   │
  │  Legal protection: Cannot claim malice if subject was offered    │
  │   opportunity to respond and declined or responded inadequately  │
  └──────────────────────────────────────────────────────────────────┘

  STRUCTURE OF CONFRONTATION:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Send written summary of findings (certified mail or email     │
  │     with read receipt) — this creates a record                   │
  │  ② Request response by deadline (reasonable — 24–48 hrs min)     │
  │  ③ Conduct interview (recorded) or accept written response       │
  │  ④ Document that subject was given full opportunity to respond   │
  │                                                                  │
  │  IF SUBJECT RESPONDS:                                            │
  │  Evaluate response: Is it factual rebuttal or PR evasion?        │
  │  Does it change any facts in the story?                          │
  │  Include response in story accurately (not truncated to look     │
  │   worse than it is)                                              │
  │                                                                  │
  │  IF SUBJECT DOES NOT RESPOND:                                    │
  │  Report: "X did not respond to multiple requests for comment     │
  │   over X days" — specific about non-response                     │
  │  Do not delay publication indefinitely waiting for response      │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Legal Exposure: Libel and Related Claims

```
DEFAMATION LAW BASICS (US)
===========================

  DEFAMATION ELEMENTS:
  ┌──────────────────────────────────────────────────────────────────┐
  │  To succeed in a defamation lawsuit, plaintiff must prove:       │
  │  ① False statement of fact (not opinion, not true)               │
  │  ② Publication to a third party                                  │
  │  ③ Identification (reader would understand who it refers to)     │
  │  ④ Fault (varies by plaintiff type — see below)                  │
  │  ⑤ Damages (actual harm — sometimes presumed)                    │
  └──────────────────────────────────────────────────────────────────┘

  NYT v. SULLIVAN (1964) — ACTUAL MALICE STANDARD:
  ┌──────────────────────────────────────────────────────────────────┐
  │  For public officials and public figures: Plaintiff must prove   │
  │  ACTUAL MALICE: Reporter knew the statement was false, OR        │
  │   acted with reckless disregard for its truth or falsity         │
  │                                                                  │
  │  This is a high bar: Good-faith belief in truth of claim,        │
  │   based on reasonable investigation, defeats actual malice       │
  │   even if claim turns out to be false                            │
  │                                                                  │
  │  PRIVATE INDIVIDUALS: Lower bar — negligence standard in most    │
  │   states (did journalist fail to take reasonable care?)          │
  └──────────────────────────────────────────────────────────────────┘

  LIBEL-PROOFING A STORY:
  ┌──────────────────────────────────────────────────────────────────┐
  │  ① Verify every factual claim independently                      │
  │  ② Attribute claims clearly to documented sources                │
  │  ③ Distinguish fact from opinion explicitly                      │
  │  ④ Give subject opportunity to respond                           │
  │  ⑤ Document all reporting (notes, emails, recordings)            │
  │  ⑥ Legal review before publication for high-risk stories         │
  │  ⑦ Include subject's response accurately in story                │
  └──────────────────────────────────────────────────────────────────┘
```

---

## Cross-References

- `03-REPORTING-WRITING.md` supplies reporting and story structure.
- `04-EDITORIAL-STANDARDS.md` supplies verification and source rules.
- `06-PRESS-FREEDOM.md` covers legal pressure, leaks, and state constraints.

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| Anonymous tip | Motive assessment, documentation, and independent corroboration | Background repetition is not independent corroboration. |
| Whistleblower documents | Secure communications, source-risk assessment, document verification | Protect the channel before evaluating the payload in detail. |
| FOIA denial | Administrative appeal, media-law advice, litigation path | Delay can be part of the institution's strategy. |
| Pre-publication lawsuit threat | Document the threat, run legal review, keep verifying | Legal review reduces avoidable exposure; it does not immunize publication. |
| Documentary record versus denial | Full subject opportunity to respond and publish denial context | The subject response is evidence handling, not veto power. |
| Private individual exposure | Stricter harm test and extra accuracy review | Legal and ethical thresholds are lower/higher respectively than for public figures. |
| Cross-border investigation | Local partners, security model, jurisdiction map | Local journalists may bear the highest retaliation risk. |
| Months-long evidence build | Chronology database and centralized document control | The investigation fails if the evidence trail cannot be audited. |

---

## Common Confusion Points

**Investigative journalism is not about opinion — it's about evidence.** The investigative reporter's job is to build an evidentiary record. The evidence speaks; the reporter is the compiler and interpreter, not the judge. Moral outrage about findings is inappropriate in the story (belongs in editorials).

**"On background" is not corroboration.** Two background sources repeating the same claim may both have gotten their information from the same original source — they are not two independent corroborating sources. Independent corroboration requires sources who obtained information independently.

**Confrontation is not ambush journalism.** Giving a subject opportunity to respond is not a "gotcha" tactic. It is a professional obligation and a legal protection. Subjects who refuse to respond are accurately reported as having refused; their refusal is itself often newsworthy.

**Legal review does not guarantee protection.** A story vetted by media lawyers can still be sued. The point of legal review is to reduce avoidable exposure (identifying unverified factual claims, checking attribution of allegations) and prepare for potential litigation, not to eliminate all legal risk.

See also [Solutions journalism](SOLUTIONS-JOURNALISM.md).
