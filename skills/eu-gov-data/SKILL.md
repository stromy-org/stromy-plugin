---
name: eu-gov-data
description: "Retrieve a specific EU public-affairs record or fact: EU acts and case law (CELLAR), procedure stages, MEPs and roll-call votes, Council documents, Commission consultations, registers, press, lobbying registers, EU funding, Eurostat/ECB statistics, specialist datasets and portals. Use for a quick official-source answer: a CELEX, ECLI or procedure reference, a procedure's current stage, how an MEP voted or a register record; the general-purpose fallback. Not for: a cited brief on one file's history, actors and votes (eu-file-tracker), vote analysis (eu-vote-analysis), transposition (eu-transposition-monitor), a pipeline scan (eu-horizon-scan), a lobbying map (eu-influence-map), a funding map (eu-funding-map), which EU skill fits (eu-guide)."
metadata:
  stromy-client-summary: "Ask open questions of the EU record: acts and court cases, procedures, votes, Council and Commission documents, lobbying, funding, statistics and open-data portals."
---
<!--
  GENERATED FILE — DO NOT EDIT.
  Owner:       scripts/sync-mcp-skill-stubs.py (via sync-on-mcp-skill-change.yml)
  Source:      MCPs/eu-gov-data/skills/eu-gov-data/SKILL.md
  This workflow pushes DIRECT to this repo's main — a local edit here will be
  overwritten or rejected non-fast-forward. Edit the source, push, then:
    gh workflow run sync-on-mcp-skill-change.yml -R stromy-org/stromy-org
  Hand-authored skill? Set `_local: true` in frontmatter instead.
-->

# EU Gov Data (MCP-hosted skill)

This skill's full instructions are hosted on the `eu-gov-data` MCP server. Do not hardcode workflow logic locally — always fetch the live version from the MCP.

## Loading instructions

1. Read the main skill instructions:
   → call the `fs_read` tool on the `eu-gov-data` MCP with `path="skills/eu-gov-data/SKILL.md"`.

   **Read it to the end.** `fs_read` returns one page at a time. If the result's `next_offset_chars` is not null — or the returned text ends in a `<<< PARTIAL READ … >>>` block — the body is incomplete: call `fs_read` again with `offset_chars` set to that value and concatenate, repeating until it comes back null. Do **not** start work on a partial skill body. Hard rules and anti-patterns often sit in the final third, and a partial read fails silently — it looks like a complete skill.

2. Discover any other skill assets, then read on demand:
   → call `fs_list` with `path="skills/eu-gov-data"`,
   → call `fs_read` with `path="skills/eu-gov-data/<file>"`.

Follow the instructions returned by the MCP exactly.

## This MCP is the only correct path

Produce this skill's output **only** by following the live SKILL.md fetched above and calling the `eu-gov-data` MCP's own tools. Do **not** substitute a local or identically-named base skill from elsewhere, and do **not** invent your own output path. A locally-produced or unbranded artifact is **wrong output, not a fallback** — it bypasses the server-side brand and quality gates.
