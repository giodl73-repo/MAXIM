# MAXIM Dewey section audit

This catalog covers the 5,000 article paths published at commit
c2256645725f9e9b0257b26794f15043d7ccd2ae. It combines the 4,200-entry
catalog and the four subsequent delivery ledgers. Each row preserves the
published code and its assignment basis so changes can be traced.

- [Entry catalog](DEWEY-ENTRIES.tsv) gives each article's current section,
  division, main class, and review status.
- [Section counts](SECTION-COUNTS.tsv) compares the published and refined
  assignments. An omitted code has no assigned entries in either snapshot.
- [Review queue](REVIEW-QUEUE.tsv) lists remaining module assignments and
  article-specific assignments still recorded under a division heading.
- [Section rules](SECTION-RULES.txt) records the module and article mappings.

The first pass changed 1,190 codes and increased the number of occupied
codes from 296 to 327. It resolved 80 entries with article rules and
placed 1,114 provisionally in narrower sections by module scope.
It carried forward 667 existing sections. The queue includes the 1,114
provisional refinements, 1,319 remaining module defaults, and 1,820
broad article assignments. A division heading can be appropriate for a
general overview. Review the article's principal subject before narrowing it.

Use the section counts to spot candidates for review. A low count can
result from broad assignments, and some codes are unassigned in Dewey.
The snapshot uses three-digit sections. Decimal subdivisions require a
more detailed subject decision. Section definitions follow the
[OCLC Dewey summaries](https://www.oclc.org/content/dam/oclc/dewey/resources/summaries/deweysummaries.pdf).

To regenerate from the repository root:

    python tools/build-dewey-section-catalog.py

The separate section and division columns let the existing DEWEY CLI
read the catalog and compute main-class statistics.
