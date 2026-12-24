---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/law/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/law/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:law:overview
kind: guide
module: law
section: law
title: 00 - Law Overview
status: source-custody
source_custody: partial
current_path: law/00-OVERVIEW.md
canonical_path: law/00-OVERVIEW.md
backsource_ids: [proof-backfill:law:00-overview, git-history:law:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 00 — Law Overview

For an account of legal validity and how it bears on interpretation and obligation, see [Philosophy of Law](../philosophy/07-PHILOSOPHY-OF-LAW.md).

## Legal System Taxonomy, Legal Reasoning, Sources of Law

---

## Big Picture: The Legal Landscape

Article VI identifies the U.S. Constitution, federal statutes enacted pursuant to it, and treaties made under U.S. authority as the supreme law of the land [@law-us-supremacy].

```
┌──────────────────────────────────────────────────────────────────────────┐
│                      LEGAL SYSTEM MAP                                    │
├─────────────────────────┬────────────────────────┬───────────────────────┤
│   COMMON LAW            │    CIVIL LAW            │   RELIGIOUS/MIXED     │
│   (UK, US, Australia,   │    (Continental Europe, │   (Saudi, Israel,     │
│   Canada, India)        │    Latin America, Japan)│    India personal law) │
│                         │                         │                       │
│   Judge-made precedent  │    Codified statutes    │   Religious text +     │
│   Stare decisis         │    Comprehensive codes  │   secular overlay      │
│   Adversarial system    │    Inquisitorial system │                       │
│   Jury trials           │    No jury in civil     │                       │
│   Equity jurisdiction   │    Judge as investigator│                       │
└─────────────────────────┴────────────────────────┴───────────────────────┘

SOURCES OF LAW HIERARCHY (US):
  Constitutional law          ← supreme; cannot be overridden
       ↓
  Federal statutes             ← enacted by Congress; preempts state law
       ↓
  Federal regulations (CFR)   ← agency rulemaking under statutory authority
       ↓
  State constitutions/statutes ← valid if not preempted by federal law
       ↓
  State regulations
       ↓
  Common law / case law        ← gap-fills where statute is silent
       ↓
  Contracts / private ordering ← parties can contract around default rules
```

---

**Formal system bridge:** Legal systems map cleanly onto formal specification systems.
Statutes are closed specifications: enumerated rules with defined scope. Common law is
an open inference system: a set of decided cases from which rules are derived by analogy,
and new cases extend the rule set. Stare decisis is the common law's version of backward
compatibility — you cannot break the prior interface without justification. Distinguishing
a prior case is providing a formal justification for why the prior rule doesn't apply to
these facts (incompatible types); overruling is deprecating the prior rule entirely.
The ratio decidendi vs obiter dicta distinction is: ratio = the holding that is part of
the formal proof; dicta = statements outside the proof that don't bind. Civil law codes
are more like closed-world type systems: the code exhaustively specifies; courts apply
deductively rather than inductively from prior cases.

## 1. Common Law vs Civil Law — Deep Difference

### Common Law: Precedent-Driven

```
Stare decisis: "stand by things decided"
  Binding precedent: same jurisdiction, higher court
  Persuasive precedent: other jurisdictions, lower courts, law review articles

Ratio decidendi: the legal reasoning essential to the decision (binding)
Obiter dicta: remarks made "by the way" (not binding, persuasive)

Distinguishing: court avoids following precedent by showing material differences
Overruling: higher court explicitly rejects prior precedent
  UK: only Supreme Court (formerly House of Lords) can overrule itself
  US: SCOTUS can overrule itself (Dobbs overruled Roe)

Equity: parallel system of law (now merged in US courts)
  Origin: Court of Chancery → Lord Chancellor
  Remedies: injunctions, specific performance, constructive trusts
  "Equity follows the law but doesn't always follow it rigidly"
  Equitable doctrines: estoppel, laches, fiduciary duty, unconscionability
```

### Civil Law: Code-Driven

```
Comprehensive codes cover entire domains:
  France: Code Civil (1804) — Napoleon; still in force
  Germany: BGB (Bürgerliches Gesetzbuch, 1900)
  Spain, Italy, Japan, Louisiana (US): civil law influenced

Method: abstract general rules → apply deductively to facts
No stare decisis formally; courts cite cases for persuasion, not as binding
Legal scholars (doctrine) have greater authority than in common law

Mixed: Quebec (civil law for private law; common for public), South Africa, Scotland
```

---

## 2. US Court Structure

```
FEDERAL COURTS:
  U.S. Supreme Court          ← 9 justices; cert petition (4 votes to grant)
       ↑                         ~60–80 cases per year; discretionary review
  U.S. Courts of Appeals       ← 13 circuits (11 numbered + DC + Federal)
  (Circuit Courts)                3-judge panels (en banc = full circuit)
       ↑
  U.S. District Courts         ← 94 districts; trial courts
  (+ Specialized: Bankruptcy, Tax, Court of Federal Claims, Court of International Trade)

CIRCUIT SPLIT: circuit courts disagree → SCOTUS more likely to grant cert

STATE COURTS:
  State Supreme Court          ← final authority on state law
       ↑
  Intermediate Appellate Courts
       ↑
  Trial Courts (various names: Superior Court, Circuit Court, District Court)

JURISDICTION:
  Federal question: "arises under" Constitution, federal statute, treaty
  Diversity: citizens of different states + amount in controversy >$75,000
  Removal: defendant can remove state case to federal court if federal jurisdiction exists
  Erie doctrine: federal court in diversity case applies state substantive law,
                 federal procedural law
```

---

## 3. Legal Reasoning Methods

```
ISSUE — RULE — APPLICATION — CONCLUSION (IRAC: standard legal analysis)
  Issue: what question of law must be resolved?
  Rule: what legal standard governs?
  Application: how does the rule apply to these facts?
  Conclusion: what result follows?

STATUTORY INTERPRETATION:
  Textualism: plain meaning of the text; nothing beyond the words (Scalia)
  Intentionalism: legislative intent; use legislative history (committee reports, floor debate)
  Purposivism: what purpose did the statute serve? interpret to advance it
  Dynamic interpretation: meaning evolves with context (living constitution)

CONSTITUTIONAL INTERPRETATION:
  Originalism: original public meaning at time of ratification
  Living constitutionalism: Constitution evolves with changing norms
  Structural argument: inferred from constitutional structure/design
  Precedent argument: stare decisis (conservative force in constitutional adjudication)

CANONS OF CONSTRUCTION:
  Expressio unius: expression of one thing excludes others
  Ejusdem generis: general term following specifics = limited to that class
  Noscitur a sociis: word is known by its associates
  Rule against surplusage: every word has meaning (drafters don't use surplus words)
  Avoid constitutional doubt: construe statute to avoid constitutional questions
```

---

## 4. Key Legal Concepts

### Standing, Ripeness, Mootness

```
ARTICLE III STANDING (constitutional minimum):
  Injury in fact: concrete, particularized, actual/imminent (not speculative)
  Causation: fairly traceable to defendant's conduct
  Redressability: favorable decision likely to redress the injury

PRUDENTIAL STANDING (judge-made, can be waived by statute):
  Third-party standing: generally can't assert others' rights
  Zone of interests: plaintiff within zone of interests protected by statute
  Generalized grievances: not adequate (everyone equally affected)

RIPENESS: claim must be mature; no advisory opinions on hypotheticals
MOOTNESS: live controversy required; voluntary cessation exception
          class actions: named plaintiff's mootness doesn't moot entire class
```

### Standard of Review

```
De novo: appellate court decides fresh (law questions, constitutional questions)
Clear error: factual findings of trial court reversed only if clearly erroneous
Abuse of discretion: discretionary calls (evidentiary rulings, sanctions)

Constitutional review standards:
  Strict scrutiny: fundamental rights or suspect classes (race, national origin)
    → law must be narrowly tailored to serve a compelling government interest
    → rarely survives; "strict in theory, fatal in fact"
  Intermediate scrutiny: quasi-suspect classes (sex, illegitimacy), commercial speech
    → substantially related to an important government interest
  Rational basis: all other cases
    → rationally related to legitimate government interest
    → very deferential; almost always upheld
```

### Civil vs Criminal

```
CRIMINAL:
  State/federal government brings action against defendant
  Beyond reasonable doubt standard (highest)
  Punishment: incarceration, fines, death penalty
  Constitutional protections: 4th, 5th, 6th, 8th Amendments

CIVIL:
  Plaintiff (private) vs defendant
  Preponderance of evidence ("more likely than not" — >50%)
  Clear and convincing evidence (some matters: fraud, punitive damages)
  Remedies: compensatory damages, punitive damages, injunction, specific performance

OJ Simpson: acquitted criminally (beyond reasonable doubt)
            found liable civilly (preponderance) → different standards
```

---

## 5. Litigation Process

```
PRE-SUIT:
  Demand letter → negotiation → potential resolution

COMPLAINT FILED:
  Service of process on defendant
  Answer (admit/deny/affirmative defenses) within 21 days (FRCP)

MOTION TO DISMISS (12(b)(6)):
  Failure to state a claim → accept all factual allegations as true; do legal sufficiency matter?
  Twombly/Iqbal plausibility pleading standard (2007/2009)

DISCOVERY:
  Interrogatories (written questions)
  Depositions (sworn oral testimony)
  Document requests (ESI — electronically stored information is massive in big cases)
  Requests for admission
  Expert witness disclosure (Rule 26 reports)
  Privilege: attorney-client privilege; work product doctrine

SUMMARY JUDGMENT (Rule 56):
  No genuine dispute of material fact; moving party entitled to judgment as a matter of law
  ~70% of federal civil cases resolve by motion practice or settlement (never trial)

TRIAL:
  Jury selection (voir dire); strikes for cause + peremptory challenges (limited)
  Opening statements → plaintiff's case → defendant's case → closing
  Directed verdict / JMOL (judgment as a matter of law)

POST-TRIAL:
  JNOV, new trial motions
  Appeal: only final judgments ordinarily appealable (final judgment rule)
```

---

## 6. Major Substantive Law Fields

The substantive fields divide into private law (governing relations between private
parties: contracts, torts, property, IP, corporate) and public law (governing
state power over individuals: constitutional, criminal, administrative, regulatory).
The private/public boundary is not sharp — employment, antitrust, and securities law
blend both, with private rights of action enforcing public regulatory schemes.

**How the fields interlock:** Contracts define the ex-ante allocation of risk and
obligations. Torts govern the residual duties not captured by contract. Property
determines what can be owned, transferred, and excluded. IP extends property logic
to information goods. Corporate law governs the internal structure of the firms that
enter contracts, commit torts, and hold property. Administrative law governs the
agencies that regulate all of the above. Criminal law adds state coercion.

| Field | Core Concepts | Key Federal/Uniform Law |
|-------|--------------|------------------------|
| **Contracts** | Offer/acceptance/consideration, breach, remedies | UCC (Art 1, 2, 9); CISG (international) |
| **Torts** | Negligence (duty/breach/causation/damages), intentional torts, strict liability | Common law; Restatements |
| **Property** | Real/personal/intellectual; ownership; encumbrances | Recording acts, UETA, copyright/patent acts |
| **Constitutional** | Structural (separation of powers, federalism) + individual rights | US Constitution; 14th Amendment |
| **Criminal** | Actus reus + mens rea; defenses; procedure | MPC (Model Penal Code) + state codes |
| **Administrative** | Agency rulemaking; notice-and-comment; arbitrary/capricious review | APA (Administrative Procedure Act) |
| **Corporate** | Entity formation; fiduciary duties; M&A | DGCL (Delaware); MBCA (Model Business Corp Act) |
| **IP** | Patent, copyright, trademark, trade secret | Patent Act; Copyright Act; Lanham Act; DTSA |
| **Labor/Employment** | Discrimination, wages, NLRA, workers' comp | Title VII, ADEA, ADA, FLSA, NLRA |
| **Antitrust** | Monopolization, restraints of trade, mergers | Sherman Act §1/§2; Clayton Act; FTC Act |
| **Privacy** | Data collection, consent, breach notification | GDPR (EU), CCPA, HIPAA |

---

## Decision Cheat Sheet

| Question | Answer |
|----------|--------|
| Is a prior court decision binding on this court? | Only if same/higher court in same jurisdiction; ratio decidendi (not dicta) |
| What standard to overturn a factual finding on appeal? | Clear error (deferential) |
| What to win on motion to dismiss? | Show complaint plausibly alleges all elements (Twombly/Iqbal) |
| Who wins if statute and common law conflict? | Statute wins (unless unconstitutional) |
| Who wins if federal and state law conflict? | Federal law wins (Supremacy Clause) |
| What constitutional review applies to racial classification? | Strict scrutiny |
| Civil burden of proof? | Preponderance (>50%); clear and convincing for some claims |
| Where to sue a corporation? | State of incorporation, principal place of business, or where cause of action arose |

---

## Common Confusion Points

**Stare decisis is not absolute:** SCOTUS can and does overrule itself (Brown overruled Plessy; Dobbs overruled Roe). Lower courts cannot overrule higher court precedent — they must follow it or distinguish it on the facts.

**Common law is not unwritten:** It's written in judicial opinions (case reporters). "Unwritten" is a historical misnomer — it means not legislatively enacted, not that it's oral tradition.

**Civil law ≠ civil (as opposed to criminal) law:** "Civil law" as a legal system (France, Germany) is completely different from "civil law" as opposed to criminal law. Context is everything.

**Federal courts are not superior to state courts on state law questions:** Erie doctrine. Federal court in diversity applies state substantive law. The Texas Supreme Court is the final word on Texas contract law, not the 5th Circuit.

**Regulations have the force of law:** Administrative rules (CFR) are not suggestions. They are binding law, enforceable like statutes, issued by agencies under delegated statutory authority (Chevron deference historically; post-Loper Bright, courts interpret statutes de novo).

**Punitive damages are civil, not criminal:** They can be enormous (BMW v. Gore established proportionality limits), but they're civil damages for outrageous conduct, not criminal punishment. No double jeopardy issue with both criminal conviction and civil punitive damages.

See also [Collective Bargaining](08-COLLECTIVE-BARGAINING.md).

See also [Traditional Laws and Customs in the Yorta Yorta Native Title Decision](09-NATIVE-TITLE-EVIDENCE-YORTA-YORTA.md).

See also [Class Actions and Collective Redress](10-CLASS-ACTIONS-COLLECTIVE-REDRESS.md).

See also [Court Interpreters and Procedural Access](11-COURT-INTERPRETERS-PROCEDURAL-ACCESS.md).

See also [Precedent Across Scottish and English Appeals](12-PRECEDENT-ACROSS-SCOTLAND-ENGLAND.md).

See also [Public Defenders and Case Assignment](13-PUBLIC-DEFENDERS-CASE-ASSIGNMENT.md).

See also [Legal Standing in Administrative Review](14-STANDING-ADMINISTRATIVE-REVIEW.md).

See also [Recognition of Foreign Judgments](15-RECOGNITION-FOREIGN-JUDGMENTS.md).

See also [Legislative Delegation and Judicial Review](16-LEGISLATIVE-DELEGATION-REVIEW.md).

See also [Landlord–Tenant Mediation and Settlement Records](17-LANDLORD-TENANT-MEDIATION.md).

See also [Bail Hearings and Pretrial Procedure](18-BAIL-PRETRIAL-HEARINGS.md).

See also [Amicus Briefs in Appellate Courts](20-AMICUS-BRIEFS-IN-APPELLATE-COURTS.md).

See also [Administrative Exhaustion Under the U.S. APA](ADMINISTRATIVE-EXHAUSTION-UNDER-THE-APA.md).

See also [Civil Default Judgments and Reopening](CIVIL-DEFAULT-JUDGMENTS-AND-REOPENING.md).

See also [Judicial review of legislation](21-JUDICIAL-REVIEW-OF-LEGISLATION.md).

See also [Marbury v. Madison and judicial review](22-MARBURY-V-MADISON-AND-JUDICIAL-REVIEW.md).

See also [The Canadian Charter’s notwithstanding clause](23-CANADIAN-CHARTER-NOTWITHSTANDING-CLAUSE.md).

See also [Public law](PUBLIC-LAW.md).

See also [Private law](PRIVATE-LAW.md).

See also [Overruling and distinguishing precedent](OVERRULING-AND-DISTINGUISHING-PRECEDENT.md).

See also [Civil codes and legal codification](CIVIL-CODES-AND-LEGAL-CODIFICATION.md).

See also [Appellate standards of review](APPELLATE-STANDARDS-OF-REVIEW.md).

See also [Rule of law](RULE-OF-LAW.md).

See also [Sources of international law](SOURCES-OF-INTERNATIONAL-LAW.md).

## Related articles

- [Court dockets and case files](COURT-DOCKETS-AND-CASE-FILES.md)
- [Court rules and practice directions in England and Wales](COURT-RULES-AND-PRACTICE-DIRECTIONS-IN-ENGLAND-AND-WALES.md)

## Related civil procedure topics

- [Evidence admissibility and evidentiary weight](EVIDENCE-ADMISSIBILITY-AND-EVIDENTIARY-WEIGHT.md)
- [Court injunctions and final relief](COURT-INJUNCTIONS-AND-FINAL-RELIEF.md)
