---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/criminology/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/criminology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:criminology:overview
kind: guide
module: criminology
section: criminology
title: Criminology - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: criminology/00-OVERVIEW.md
canonical_path: criminology/00-OVERVIEW.md
backsource_ids: [proof-backfill:criminology:00-overview, git-history:criminology:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Criminology — Landscape and Taxonomy

## The Big Picture

**Systems-thinking bridge:** Criminology's theory-to-policy pipeline is a control loop: a theory specifies a causal model (e.g., blocked opportunity causes crime), measurement instruments operationalize variables (self-report surveys, arrest records), and intervention evaluation closes the loop (does expanding opportunity reduce crime?). The field's perpetual debate between theories is a model-selection problem under observational data constraints — causal identification is hard precisely because randomized experiments on criminal justice policy are rare and ethically constrained. Comparative criminology (09) partially compensates by treating nations as natural experiments.

Criminology spans explanatory theory (why crime occurs), institutional analysis (how justice systems respond), and policy evaluation (what interventions actually work). The field sits at the intersection of sociology, psychology, economics, and law.

```
CRIMINOLOGY CAUSAL-INSTITUTIONAL FLOW
======================================

EXPLANATORY THEORIES          CRIME TYPES
(causal model)                (phenomena to be explained)
--------------------          ----------------------
Classical / Rational Choice   Street / violent
Strain / Anomie          -->  Property
Social Control                White-collar
Differential Association      Organized / transnational
Labeling / Conflict           Cybercrime
Life-Course / Desistance      State crime / genocide
        |
        | theory predicts incidence and distribution
        v
JUSTICE SYSTEM RESPONSE       POLICY LEVERS
(institutional reaction)      (intervention targets)
-----------------------       ----------------
Police (detection)            Deterrence (raise cost)
Courts (adjudication)    -->  Incapacitation (remove offender)
Corrections (custody)         Rehabilitation (change offender)
Probation / Parole            Restoration (repair harm)
Reentry (transition)          Prevention (reduce opportunity)
        |
        | outcomes feed back to theory evaluation
        v
POLICY EVALUATION
(does the intervention work? causal identification challenge)
```

---

## Theoretical Genealogy

```
1700s   ENLIGHTENMENT / CLASSICAL
        Beccaria (1764), Bentham (1789)
        Crime as rational choice; punishment as deterrence
               |
               v
1890s   POSITIVIST / BIOLOGICAL
        Lombroso -- atavistic criminal type (now discredited)
        Ferri -- social factors matter too
               |
               v
1920s   CHICAGO SCHOOL (Ecological)
        Park, Burgess, Shaw, McKay
        Crime as product of urban disorganization
               |
        +------+--------+
        |               |
        v               v
1938    STRAIN/ANOMIE   DIFFERENTIAL ASSOCIATION
        Merton          Sutherland
        Blocked goals   Criminal learning in groups
        |               |
        v               v
1960s   LABELING        WHITE-COLLAR
        Lemert, Becker  Sutherland expands
        Deviance is     Corporate crime redefined
        constructed
        |
        v
1969    SOCIAL CONTROL
        Hirschi -- bonds to society prevent crime
        |
        v
1979    ROUTINE ACTIVITY
        Cohen & Felson -- opportunity structure
        |
        v
1990s   LIFE-COURSE / DESISTANCE
        Sampson & Laub -- turning points
        |
        v
2000s   BIOSOCIAL / INTEGRATED
        Genetic x environment interactions
        Neurological correlates
        |
        v
2010s+  ALGORITHMIC JUSTICE / DIGITAL
        Predictive policing, algorithmic bail
        Cybercrime, dark web, cryptocurrency
```

---

## Core Theoretical Families

| Family | Key Claim | Level of Analysis | Policy Implication |
|--------|-----------|-------------------|--------------------|
| **Classical** | Crime = rational calculation of cost/benefit | Individual | Increase deterrence, swift punishment |
| **Strain** | Crime = frustrated access to legitimate goals | Social structure | Expand opportunity, reduce inequality |
| **Social Control** | Crime = weak bonds to conventional society | Social bonds | Strengthen family, school, community |
| **Labeling** | Crime = created by societal reaction | Interaction/labels | Divert, decriminalize, reduce stigma |
| **Differential Association** | Crime = learned in intimate groups | Social learning | Disrupt criminal networks, mentorship |
| **Conflict** | Crime = power and class struggle | Macro/political | Challenge power structures |
| **Life-Course** | Crime = contingent on life events and turning points | Longitudinal | Target critical transitions |
| **Routine Activity** | Crime = motivated offender + suitable target + absent guardian | Situational | Environmental design, guardianship |

---

## Crime Measurement: The Dark Figure Problem

The National Crime Victimization Survey captures incidents within its survey scope whether or not victims reported them to police. Law enforcement data reflect crimes reported to and recorded by police [@bjs-crime-measures].

```
+----------------------------------------------------------+
|                  CRIME ICEBERG                           |
+----------------------------------------------------------+
|                                                          |
|  ~~~~ WATERLINE ~~~~                                     |
|                                                          |
|  OFFICIAL STATISTICS (UCR, NIBRS, police data)          |
|  [visible tip]                                           |
|                                                          |
|  DARK FIGURE                                             |
|  - Not reported to police                                |
|  - Reported but not recorded                             |
|  - Crimes police don't discover (white-collar, drugs)    |
|  [submerged mass]                                        |
|                                                          |
|  SELF-REPORT SURVEYS (NCVS, BCS, ICVS)                  |
|  [attempts to measure submerged portion]                 |
+----------------------------------------------------------+
```

**Key measurement sources:**
- **UCR (Uniform Crime Reports)** -- police agency reports, FBI-compiled, hierarchy rule problem
- **NIBRS (National Incident-Based Reporting)** -- replaces UCR, incident-level data
- **NCVS (National Crime Victimization Survey)** -- household survey, catches unreported crime
- **Self-report studies** -- captures offending behavior directly, good for drug/minor crime
- **ICVS (International Crime Victimization Survey)** -- cross-national comparison

---

## Criminal Justice System: Funnel Model

```
100 crimes committed
         |
         v
  40 reported to police
         |
         v
  25 cleared by arrest
         |
         v
  15 prosecuted
         |
         v
   8 convicted
         |
         v
   4 incarcerated

  The "funnel effect" -- most crime never reaches punishment.
  What filters at each stage is not random.
```

---

## Key Distinctions

### Crime vs. Deviance

```
  DEVIANCE                    CRIME
  --------                    -----
  Violation of social norms   Violation of legal norms
  Context-dependent           State-enforced
  Examples: being rude,       Examples: theft, assault,
  tattoos in some contexts    fraud

  OVERLAP: Most crime is deviant;
           not all deviance is crime;
           not all crime is morally deviant (victimless)
```

### Mala in Se vs. Mala Prohibita

```
  MALA IN SE              MALA PROHIBITA
  (wrong in itself)       (wrong because prohibited)
  ---------------         ----------------------
  Murder, rape, theft     Drug possession, jaywalking,
                          tax evasion, speeding
  Near-universal          Varies by jurisdiction,
  consensus               era, political climate
```

### Primary vs. Secondary Deviance (Lemert)

```
  PRIMARY DEVIANCE         SECONDARY DEVIANCE
  ----------------         ------------------
  Initial rule violation   Deviance adopted as
  (anyone can do it)       master identity in
                           response to labeling

  You shoplift once  -->  Police/courts label you
                          "criminal"  -->
                          You internalize label  -->
                          Criminal career begins
```

---

## Criminology Module Map

```
+------------------------------------------------------------------+
|  This Directory                                                  |
+------------------------------------------------------------------+
|  01-CLASSICAL-THEORIES    Beccaria, Bentham, rational choice,    |
|                           deterrence theory, choice architecture  |
|                                                                  |
|  02-STRAIN-ANOMIE         Durkheim, Merton, Cohen, Cloward-Ohlin,|
|                           Agnew's general strain theory           |
|                                                                  |
|  03-SOCIAL-CONTROL        Hirschi bonds, labeling, Becker,       |
|                           conflict theory, critical criminology   |
|                                                                  |
|  04-WHITE-COLLAR          Sutherland's definition, corporate      |
|                           crime, fraud typologies, prosecution    |
|                                                                  |
|  05-ORGANIZED-CRIME       Structures, hierarchies, illicit        |
|                           markets, transnational networks         |
|                                                                  |
|  06-POLICING              Strategies, hot spots, community,       |
|                           racial bias, accountability, reform     |
|                                                                  |
|  07-INCARCERATION         Mass incarceration drivers, costs,      |
|                           racial disparities, policy alternatives |
|                                                                  |
|  08-DESISTANCE            Life-course, turning points, reentry,   |
|                           rehabilitation programs, evidence base  |
|                                                                  |
|  09-COMPARATIVE           Cross-national crime patterns,          |
|                           justice system models, punitiveness     |
+------------------------------------------------------------------+
```

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| A deterrence or rational-choice claim | Compare perceived certainty, severity, swiftness, opportunity, target hardening, and bounded rationality. | Certainty usually matters more than severity, and many offenses are not fully calculated. |
| Neighborhood crime concentration | Examine strain, social disorganization, collective efficacy, segregation, labor markets, and routine activity. | Area effects and individual choices interact; do not reduce causation to poverty alone. |
| Why people comply with law | Use social bonds, legitimacy, informal control, self-control, and opportunity structure. | Non-offending is produced by social integration, not just fear of punishment. |
| Justice-system amplification | Track labeling, criminal records, surveillance, school/prison pathways, and employment exclusion. | System response can create feedback loops without implying original innocence. |
| White-collar or corporate crime | Inspect organizational incentives, regulatory gaps, accounting opacity, opportunity, and elite impunity. | Harm can be massive even when violence is absent. |
| Organized crime | Map market demand, protection rackets, hierarchy/network form, violence governance, and state corruption. | Organizations vary from loose networks to bureaucratic cartels. |
| A policing intervention | Check evidence base, displacement, legitimacy, hot spots, focused deterrence, and community trust. | Effective crime reduction can fail politically if legitimacy collapses. |
| Incarceration or desistance | Separate sentencing policy, incapacitation, deterrence, rehabilitation, aging out, employment, and family ties. | More punishment is not the same as more public safety. |

---

## Cross-References

- `01-CLASSICAL-THEORIES.md` gives the deterrence and rational-choice baseline.
- `03-SOCIAL-CONTROL.md` explains informal and institutional regulation of behavior.
- `07-INCARCERATION.md` connects criminological theory to punishment systems and policy outcomes.

---

## Common Confusion Points

**Criminology vs. Criminal Justice**
Criminology is the academic study of crime causation, patterns, and social responses. Criminal justice is the applied institutional system (police + courts + corrections). Criminology informs CJ policy but is analytically prior -- like epidemiology vs. public health administration.

**Consensus vs. Conflict View of Law**
Classical and most mainstream criminology assumes criminal law reflects societal consensus. Conflict/critical criminology argues law reflects the interests of dominant classes -- criminalization is a political act. Both views partially hold; the tension is empirically productive.

**Correlation vs. Causation in Crime Research**
Poverty correlates with crime. Poverty does not straightforwardly cause crime -- most poor people do not offend. The causal mechanisms run through social disorganization, strain, and weakened bonds, not poverty itself.

**Punishment vs. Deterrence**
Deterrence has two levers: *certainty* of punishment and *severity* of punishment. Research consistently shows certainty matters far more than severity. Mandatory minimums increase severity without increasing certainty -- limited deterrent effect.

## Reading crime statistics

- [How many people stand behind a victimization rate?](HOW-MANY-PEOPLE-STAND-BEHIND-A-VICTIMIZATION-RATE.md) · Why do 22.5 violent victimizations per thousand and a prevalence of 1.36 per cent belong in the same report?
