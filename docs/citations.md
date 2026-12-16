# Citing sources in MAXIM

Add source metadata to the shared bibliography in `.mkdocs/references.json`
as a CSL JSON record with a stable `id`. Cite it after the claim with
`[@key]` or include a locator with `[@key, §5]`. Reuse the same key in
other guides. The site numbers citations by first appearance and lists each
cited source once under **References**.
The site accepts line wraps within a locator in the same paragraph.

For example, Raft presents leader election, log replication, and safety
as separate parts of the consensus algorithm. [@ongaro2014raft, §5]

Use a Markdown footnote for an aside.[^aside]

[^aside]: A footnote can give readers context without interrupting the explanation.

Verify that the source supports the claim and that the locator leads to
the relevant passage. Keep the bibliography entry's original publication
details and use a publisher URL or other stable source link.

For a source with a DOI, MDKIT's `tools/markdown-citations/import_doi.py`
can draft a record. Supply `--key` and point `--bibliography` at
MAXIM's `.mkdocs/references.json` to check whether the DOI or key already
exists. Review the returned metadata and add the locator when you cite it.

## Measure published coverage

Run `python tools/audit-guide-citations.py --site <built-site> --output coverage.json`
against a local MkDocs build. The report lists each numbered guide route,
search-index presence, rendered citation links, and bibliography entries.
For guides without generated entries, it also flags conventional source
headings that may contain references worth preserving. An editorial review
record is the evidence that the cited material supports the claims.

To compare with a frozen release inventory, add `--baseline <inventory.tsv>`.
The report lists new or retired routes and existing routes that gained or
lost all inline citations.
