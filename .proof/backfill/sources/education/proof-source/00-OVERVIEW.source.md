---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/education/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/education/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:education:overview
kind: guide
module: education
section: education
title: Education - Landscape and Taxonomy
status: source-custody
source_custody: partial
current_path: education/00-OVERVIEW.md
canonical_path: education/00-OVERVIEW.md
backsource_ids: [proof-backfill:education:00-overview, git-history:education:00-overview]
concepts: [overview]
root_concepts: [overview]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Education — Landscape and Taxonomy

## The Big Picture

Education science spans how learning works (cognitive and developmental science), how teaching is designed (pedagogy and curriculum), how systems are organized (institutional structure and policy), and how power operates within and through education (sociology and equity). The field is uniquely practical: every finding eventually confronts the classroom, the teacher, and the learner.

```
EDUCATION SYSTEM: CAUSAL RELATIONSHIPS
=======================================

  LEARNING SCIENCE                    PEDAGOGY / CURRICULUM
  (how learning works)   --------->   (how to design instruction)
  ---------------        informs      ----------------------
  Behaviorism                         Learning objectives taxonomy
  Cognitive/information               Curriculum design models
  processing                          Instructional design
  Constructivism                      Assessment (formative/summative)
  Social-cultural (Vygotsky)          Project-based learning
  Cognitive science applied           Universal Design for Learning
  (spacing, retrieval)
       |                                        |
       | theory shapes                          | design shapes
       v                                        v
  DEVELOPMENTAL LEARNING              EDUCATIONAL TECHNOLOGY
  (who can learn what, when)          (tools that implement design)
  -------------------    --------->   ----------------------
  Piaget: stages         constrains   MOOCs, LMS platforms
  Vygotsky: ZPD                       Adaptive learning
  Socialization                       AI tutors / ITS
  Language acquisition                Completion crisis
       |                                        |
       | explains gaps in                       | measured by / produces
       v                                        v
  SOCIOLOGY OF EDUCATION              POLICY OUTCOMES
  (who gets what education)           (equity, access, attainment)
  ----------------------   ------->   ----------------------
  Social reproduction      drives     Achievement gaps
  Cultural capital         policy     Completion rates
  Equity and access        reform     Credential value
```

---

## Theoretical Genealogy

```
  1700s   ROUSSEAU (Emile, 1762)
          Child-centered education; natural development.
          Formal schooling corrupts natural learning.
          Indirect education vs. direct instruction.
                 |
                 v
  1800s   HERBART, PESTALOZZI, FROEBEL
          Activity-based learning.
          Kindergarten (Froebel): play as learning.
                 |
                 v
  1900s   PROGRESSIVE EDUCATION (Dewey)
          "Learning by doing."
          Education as democracy preparation.
          Experiential curriculum.
                 |
          .------+--------.
          |               |
          v               v
  1910s-  BEHAVIORISM     COGNITIVE DEVELOPMENT
  1960s   Thorndike,      Piaget: stages of development.
          Watson, Skinner. Vygotsky: social learning, ZPD.
          Stimulus-response. Bruner: discovery learning.
          Programmed         |
          instruction.       |
                |            v
                v    1950s-  INFORMATION PROCESSING
          1960s-     1980s   Cognitive revolution.
          MASTERY            Working memory.
          LEARNING           Schemas.
          Bloom taxonomy.    Long-term memory.
                |            |
                '---------+--'
                          |
                          v
                  1990s-  COGNITIVE SCIENCE APPLIED
                          Spacing effect.
                          Retrieval practice.
                          Interleaving.
                          Worked examples.
                          Desirable difficulties.
                          |
                          v
                  2000s+  DIGITAL / AI
                          MOOCs, adaptive learning.
                          AI tutors.
                          Learning analytics.
                          Completion crisis research.
```

---

## Major Frameworks

The National Academies’ synthesis treats social and cultural context as part of learning itself. A learning activity brings together what the learner already knows, the practices of the setting, and the opportunities to participate [@nasem-how-people-learn-ii, chapter 2].

| Framework | Core Claim | Level of Analysis | Policy Implication |
|-----------|-----------|-------------------|--------------------|
| **Behaviorism** | Learning = behavior change through reinforcement | Individual | Structured reinforcement, direct instruction |
| **Cognitive constructivism** (Piaget) | Learners build knowledge through active experience | Developmental/individual | Age-appropriate tasks; discovery learning |
| **Social constructivism** (Vygotsky) | Learning is social; ZPD is the productive zone | Social/cultural | Scaffolding, collaborative learning |
| **Information processing** | Working memory limits constrain learning | Cognitive architecture | Reduce extraneous load; use schemas |
| **Cognitive load theory** | Manage intrinsic/extraneous/germane load | Instructional design | Worked examples, segmenting, signaling |
| **Spacing/retrieval** | Spaced practice + retrieval practice = durable learning | Cognitive science | Redesign schedules and assessment |
| **Sociocultural** | Context, identity, and power shape learning | Macro/social | Culturally responsive teaching; equity |

---

## Education System Architecture (US)

```
  US EDUCATION SYSTEM LAYERS
  ===========================

  K-12 (public):
    Governed by states and local school districts.
    Federal role: Title I (funding for high-poverty),
    IDEA (special education), ESEA/Every Student Succeeds Act.
    ~13,000 school districts; enormous variation.

  K-12 (private):
    ~25% of students in private (charter + parochial + independent)
    Charter schools: publicly funded, independently operated.
    Voucher programs: public funds for private tuition.

  HIGHER EDUCATION:
    Community colleges: 2-year, open access.
    State universities: 4-year, regional.
    Research universities (R1): doctoral/research focused.
    Private liberal arts: residential, discussion-based.
    Flagship state universities: state's academic peak.
    For-profit: very mixed quality; some predatory.

  CREDENTIALING:
    High school diploma.
    Associate's degree (2-year).
    Bachelor's degree (4-year).
    Graduate degrees: MA, MS, PhD, JD, MD, MBA.
    Vocational certifications.
    Micro-credentials / badges (emerging).
```

---

## Education Module Map

```
+------------------------------------------------------------------+
|  This Directory                                                  |
+------------------------------------------------------------------+
|  01-LEARNING-THEORY       Behaviorism, cognitive, constructiv-   |
|                           ism -- theoretical lineage             |
|                                                                  |
|  02-PIAGET-VYGOTSKY       Developmental stages, ZPD,            |
|                           scaffolding, language and thought      |
|                                                                  |
|  03-COGNITIVE-SCIENCE-EDU Spacing effect, retrieval practice,    |
|                           interleaving, cognitive load theory    |
|                                                                  |
|  04-CURRICULUM            Bloom's taxonomy, backward design,     |
|                           UbD, scope and sequence                |
|                                                                  |
|  05-ASSESSMENT            Formative, summative, authentic;       |
|                           standardized testing critique          |
|                                                                  |
|  06-HIGHER-EDUCATION      Structure, mission, credentialism,     |
|                           student debt, tenure system            |
|                                                                  |
|  07-MOOCS-DIGITAL         History, xMOOC vs. cMOOC, completion  |
|                           crisis, adaptive learning platforms    |
|                                                                  |
|  08-EQUITY                Reproduction theory, cultural capital, |
|                           achievement gap, integration research  |
|                                                                  |
|  09-FUTURE-LEARNING       AI tutors, personalization,            |
|                           mastery-based models, challenges       |
+------------------------------------------------------------------+
```

---

## Decision Cheat Sheet

| If you need to diagnose... | Start With | Key Caveat |
|---|---|---|
| A learning claim | Compare cognitive load, prior knowledge, retrieval practice, feedback, motivation, and constructivist sense-making. | "Active learning" is not a method by itself; the mechanism matters. |
| An age/readiness claim | Use Piaget for developmental constraints and Vygotsky for ZPD/scaffolding opportunities. | Stages are sequences, not rigid age gates. |
| A study-technique claim | Check spacing, retrieval, interleaving, elaboration, worked examples, and transfer. | Fluency during study is not the same as durable learning. |
| A curriculum design problem | Start with backward design, learning objectives, assessment alignment, sequencing, and cognitive demand. | Coverage is not curriculum; alignment is the core design constraint. |
| An assessment problem | Separate formative, summative, diagnostic, validity, reliability, and incentive effects. | Assessment changes behavior; it is never a neutral measurement layer. |
| A higher-education claim | Inspect financing, credential value, governance, research incentives, labor market signaling, and student outcomes. | Institutional prestige can hide very different educational production functions. |
| An equity or achievement-gap claim | Analyze socioeconomic structure, cultural capital, school resources, tracking, discrimination, and measurement. | Gaps are multi-causal; avoid reducing them to either family or school alone. |
| An AI/digital-learning claim | Test personalization, feedback latency, mastery evidence, completion rates, teacher workflow, and access. | Novel tooling does not repeal motivation, assessment, or institutional constraints. |

---

## Cross-References

- `01-LEARNING-THEORY.md` gives the theoretical baseline for how learning is modeled.
- `03-COGNITIVE-SCIENCE-EDU.md` supplies evidence-backed study and instruction mechanisms.
- `05-ASSESSMENT.md` explains measurement, grading, and validity.

## Common Confusion Points

**Learning Theory vs. Educational Philosophy**
Learning theory describes empirically how learning occurs (cognitive processes, behavioral reinforcement). Educational philosophy asks normative questions: what is education for? (Dewey: democracy; Freire: liberation; classical: truth). These are different levels of analysis. Good education needs both.

**Cognitive Science vs. Folk Theories of Learning**
Most people believe they learn best through their "learning style" (visual, auditory, kinesthetic). This is a widely-held belief with essentially no empirical support. Cognitive science has identified what actually works (spacing, retrieval, interleaving) -- and these are often counterintuitive and effortful.

**Constructivism Is Not Discovery Learning**
Constructivism (Piaget, Vygotsky) says learners build knowledge through active engagement. This is a theory of how learning works, not a prescription for "minimal guidance" teaching. Well-designed explicit instruction is constructivist in the relevant sense -- it guides learners to build accurate knowledge structures. Discovery learning with minimal guidance often fails, especially for novices.

**Assessment Drives Learning (Goodhart's Law)**
What gets measured gets managed. High-stakes standardized testing creates incentives to teach to the test, narrow the curriculum, and exclude difficult-to-test competencies (creativity, collaboration, civic participation). Assessment design is not neutral -- it shapes what education produces.


## Further reading in MAXIM

- [Apprenticeship Systems and Qualifications](11-APPRENTICESHIP-SYSTEMS-QUALIFICATIONS.md)

See also [Teacher Induction and Mentorship](19-TEACHER-INDUCTION-MENTORSHIP.md).

See also [Prior Learning Assessment in Higher Education](20-PRIOR-LEARNING-ASSESSMENT.md).

See also [School Attendance Registers as Historical Evidence](22-SCHOOL-ATTENDANCE-REGISTERS-EVIDENCE.md).

See also [Curricular Tracking and Course Placement](23-CURRICULAR-TRACKING-COURSE-PLACEMENT.md).

See also [Trade Schools and Apprenticeship Articulation](24-TRADE-SCHOOLS-APPRENTICESHIP.md).

See also [School Inspection and Improvement Plans](25-SCHOOL-INSPECTION-IMPROVEMENT.md).

See also [Adult Literacy Instruction and Placement](26-ADULT-LITERACY-PLACEMENT.md).

See also [Special Education Eligibility and Placement](27-SPECIAL-EDUCATION-ELIGIBILITY-PLACEMENT.md).

See also [Community College Transfer Agreements](30-COMMUNITY-COLLEGE-TRANSFER-AGREEMENTS.md).

See also [Rural Multigrade Schools and Escuela Nueva](RURAL-MULTIGRADE-SCHOOLS-AND-ESCUELA-NUEVA.md).

See also [School Textbook Adoption](SCHOOL-TEXTBOOK-ADOPTION.md).

See also [Adult Education Evening Institutes](ADULT-EDUCATION-EVENING-INSTITUTES.md).

See also [Education systems and pathways](34-EDUCATION-SYSTEMS-AND-PATHWAYS.md).

See also [Compulsory schooling](33-COMPULSORY-SCHOOLING.md).

See also [School funding sources](37-SCHOOL-FUNDING-SOURCES.md).

See also [Higher education qualification levels](35-HIGHER-EDUCATION-QUALIFICATION-LEVELS.md).

See also [Noncredit workforce education at community colleges](36-NONCREDIT-WORKFORCE-EDUCATION-AT-COMMUNITY-COLLEGES.md).

See also [Apprenticeship agreements](32-APPRENTICESHIP-AGREEMENTS.md).

See also [Vocational education](38-VOCATIONAL-EDUCATION.md).

See also [Adult education](39-ADULT-EDUCATION.md).

See also [Early childhood education](40-EARLY-CHILDHOOD-EDUCATION.md).

See also [Special education](41-SPECIAL-EDUCATION.md).

See also [Educational acceleration](42-EDUCATIONAL-ACCELERATION.md).

See also [School accountability](43-SCHOOL-ACCOUNTABILITY.md).

See also [Inclusive education](INCLUSIVE-EDUCATION.md).

See also [Literacy and schooling](LITERACY-AND-SCHOOLING.md).

See also [Curriculum in policy and practice](CURRICULUM-IN-POLICY-AND-PRACTICE.md).

See also [Evidence and inference in educational assessment](EVIDENCE-AND-INFERENCE-IN-EDUCATIONAL-ASSESSMENT.md).

See also [Educational attainment](EDUCATIONAL-ATTAINMENT.md).

See also [Finland's comprehensive school reform](FINLANDS-COMPREHENSIVE-SCHOOL-REFORM.md).

See also [School health services](../public-health/SCHOOL-HEALTH-SERVICES.md).

See also [Educational credentials and labor markets](EDUCATIONAL-CREDENTIALS-AND-LABOR-MARKETS.md).

## Related education policies and practices

- [School admissions lotteries](SCHOOL-ADMISSIONS-LOTTERIES.md)
- [Student mobility across districts](STUDENT-MOBILITY-ACROSS-DISTRICTS.md)
- [School library collection policies](SCHOOL-LIBRARY-COLLECTION-POLICIES.md)
- [Multilingual report cards](MULTILINGUAL-REPORT-CARDS.md)
- [Dual enrollment between schools and colleges](DUAL-ENROLLMENT-BETWEEN-SCHOOLS-AND-COLLEGES.md)

## Related readings

- [Adult Literacy Classes and Local Language Choice](ADULT-LITERACY-CLASSES-AND-LOCAL-LANGUAGE-CHOICE.md)
- [Community Learning Centers and Program Access](COMMUNITY-LEARNING-CENTERS-AND-PROGRAM-ACCESS.md)
- [Recognizing Skills in Nonformal Adult Education](RECOGNIZING-SKILLS-IN-NONFORMAL-ADULT-EDUCATION.md)
- [Paid Educational Leave and Adult Basic Education](PAID-EDUCATIONAL-LEAVE-AND-ADULT-BASIC-EDUCATION.md)
- [Library Partnerships in Adult Literacy Delivery](LIBRARY-PARTNERSHIPS-IN-ADULT-LITERACY-DELIVERY.md)
- [Articulation Agreements and Credit Transfer](ARTICULATION-AGREEMENTS-AND-CREDIT-TRANSFER.md)
- [Institutional and Programmatic Accreditation](INSTITUTIONAL-AND-PROGRAMMATIC-ACCREDITATION.md)
- [CUNY Placement into Introductory College Courses](CUNY-PLACEMENT-INTO-INTRODUCTORY-COLLEGE-COURSES.md)
- [Stackable Credentials in Community Colleges](STACKABLE-CREDENTIALS-IN-COMMUNITY-COLLEGES.md)
- [Academic Advising Before Major Declaration](ACADEMIC-ADVISING-BEFORE-MAJOR-DECLARATION.md)
- [ACE Recommendations and Credit for Prior Learning](ACE-RECOMMENDATIONS-AND-CREDIT-FOR-PRIOR-LEARNING.md)
- [Student Course Load and Degree Progress](STUDENT-COURSE-LOAD-AND-DEGREE-PROGRESS.md)
- [Institutional Research and Cohort Retention](INSTITUTIONAL-RESEARCH-AND-COHORT-RETENTION.md)
- [California General Education Transfer Certification](CALIFORNIA-GENERAL-EDUCATION-TRANSFER-CERTIFICATION.md)
- [Competency-Based Assessment in Degree Programs](COMPETENCY-BASED-ASSESSMENT-IN-DEGREE-PROGRAMS.md)
