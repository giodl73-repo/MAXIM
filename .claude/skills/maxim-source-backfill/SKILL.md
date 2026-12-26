---
name: maxim-source-backfill
description: "Optional legacy local export, only on explicit request. Ordinary MAXIM edits use Markdown directly."
tags: [maxim, source-corpus, proof, crop, mdport, fletch, backfill]
---

# maxim-source-backfill

Backfill a numbered MAXIM module directory into the shared source-corpus flow:
PROOF preserves source fidelity and structured sidecars, MDCROP defines views,
MDPORT emits portable packs, and FLETCH publishes fetchable cachelines.

## Usage

```text
/maxim-source-backfill module computing --module-id computing-software
/maxim-source-backfill module data-science --module-id data-science
```

Use a disposable checkout for this legacy export because the helper may
modify guide frontmatter. Keep factual custody marked `partial` until
authentic external backsources are attached.

## Procedure

1. Check the repo is clean or understand existing edits before changing files.
2. Run the helper in this skill:

   ```powershell
   Set-Location C:\src\MAXIM
   python .claude\skills\maxim-source-backfill\scripts\module_source_backfill.py `
     --module-dir computing `
     --module-id computing-software `
     --validate
   ```

3. Review any PROOF errors. Fix real article issues, usually:
   - wide emoji inside ASCII boxes or fenced layout blocks;
   - markdown table column mismatches;
   - malformed frontmatter.
4. Re-run the helper with `--validate` until it passes.
5. Inspect the generated counts:
   - guide count;
   - PROOF round-trip pass/fail;
   - markdown table count;
   - structured block count;
   - FLETCH registry entry count.
6. Leave the generated exports outside version control.

## Generated surfaces

For a module with numbered guides, the helper generates or refreshes:

| Surface | Path pattern |
|---|---|
| Guide frontmatter | `{module-dir}/NN-*.md` |
| MDCROP guide views | `.mdcrop/views/maxim-{module-id}-{guide-slug}.json` |
| MDCROP module view | `.mdcrop/views/maxim-{module-id}-source-corpus.json` |
| MDPORT guide packs | `.mdport/packs/maxim-{module-id}-{guide-slug}.mdport.json` |
| MDPORT module pack | `.mdport/packs/maxim-{module-id}-source-corpus.mdport.json` |
| PROOF literal sources | `.proof/backfill/sources/{module-id}/proof-source/*.source.md` |
| PROOF table sidecars | `.proof/backfill/sources/{module-id}/proof-source/*.tables.json` |
| PROOF block sidecars | `.proof/backfill/sources/{module-id}/proof-source/*.blocks.json` |
| Source records | `.proof/backfill/sources/{module-id}/*.source-record.md` |
| Module ledger | `.proof/backfill/modules/{module-id}.json` |
| FLETCH registry | `.fletch/registries/maxim-{module-id}-source-corpus.json` |

## Validation

The helper's `--validate` mode runs:

```powershell
cargo run --manifest-path C:\src\proof\Cargo.toml --quiet -- check <module guides>
cargo run --manifest-path C:\src\MDCROP\Cargo.toml --quiet -- view --inspect --dir .mdcrop\views --strict
cargo run --manifest-path C:\src\FLETCH\Cargo.toml --bin fletch-cli --quiet -- registry validate --file <registry>
git diff --check
```

It also checks every registry shaft path exists.

## Rules

- Edit the guide Markdown directly. Ordinary changes require no export.
- Do not hand-edit generated source-corpus outputs unless the task explicitly
  changes the generator/schema: `.proof/backfill/sources/**`,
  `.proof/backfill/modules/**`, `.mdcrop/views/**`, `.mdport/packs/**`, and
  `.fletch/registries/**` are regenerated from the guide source.
- Keep generated outputs local.
- Do not mark source custody complete in first pass.
- Preserve existing frontmatter values when present.
- Keep MDCROP/MDPORT/PROOF interpretation out of FLETCH core; FLETCH only fetches
  and verifies generic cache entries.
- PROOF rendered output should omit frontmatter by default; MDPORT carries
  frontmatter metadata.
- Review any defects in the canonical Markdown before changing a guide.
