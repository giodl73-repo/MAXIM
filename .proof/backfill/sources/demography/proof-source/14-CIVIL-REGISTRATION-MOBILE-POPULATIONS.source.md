---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.md or promote .proof/backfill/sources/demography/proof-source/14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.source.md after review"
proof_original: "14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.md"
proof_repair_command: "proof backfill 14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.md --output-source .proof/backfill/sources/demography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:demography:civil-registration-mobile-populations
kind: guide
module: demography
section: demography
title: "Civil Registration for Mobile Populations"
status: in-review
source_custody: partial
current_path: demography/14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.md
canonical_path: demography/14-CIVIL-REGISTRATION-MOBILE-POPULATIONS.md
backsource_ids: [proof-backfill:demography:14-civil-registration-mobile-populations, git-history:demography:14-civil-registration-mobile-populations]
concepts: [civil, registration, mobile, populations]
root_concepts: [civil, registration]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 14 — Civil Registration for Mobile Populations

## The Big Picture

```
vital event -> notification -> civil register -> certificate
      |
place of event can differ from residence and registration site
```

Civil registration records vital events such as births and deaths. For families who move, the event may occur far from their usual residence or after they have left the jurisdiction that issued their identity documents. A system can improve access by giving people a practical way to report an event while preserving the information needed for the legal record and statistical tabulation. [@r3UnRegistrationFramework] [@r3UnVitalPrinciples]

| Location field | What it records |
| --- | --- |
| Place of occurrence | Where the event happened |
| Place of usual residence | The relevant person’s residence under the statistical definition |
| Registration office or service point | Where the report entered the registration process |

## A birth away from home

Suppose a seasonally mobile family has a child in a hospital in district B while usually residing in district A. The hospital’s notification supplies evidence of the birth. The responsible registrar creates the civil record under the applicable rules. For a table of births by maternal residence, the event can count toward district A. For a table of births in hospitals, it belongs at the facility in district B. Keeping both fields lets the two tables answer different questions while referring to the same event. [@r3UnVitalPrinciples, geographic characteristics] [@r3UnhcrContinuousReg]

## Bringing registration to the event

Mobile civil registration units or referrals from health facilities can reduce the distance between families and the registrar. The United Nations framework also discusses forms of evidence for people who lack standard documents. UNHCR guidance distinguishes notification, entry in the national civil register, and issuance of a certificate. A registration record created for another administrative purpose can help a family reach that process. It does not automatically establish that the competent registrar entered the event. [@r3UnRegistrationFramework, registration of births] [@r3UnhcrContinuousReg]

## Related entries

- [Vital Registration and Completeness Assessment](10-VITAL-REGISTRATION-COMPLETENESS.md) explains how missing registrations are estimated.
- [Internal Migration and Usual Residence Rules](13-INTERNAL-MIGRATION-USUAL-RESIDENCE.md) examines how census residence is assigned.

## Public authority in France

- [How Paris replaced the registers lost in 1871](../social-history/HOW-PARIS-REPLACED-THE-REGISTERS-LOST-IN-1871.md) · Why might a record of a Paris birth in 1840 have been created decades later?
