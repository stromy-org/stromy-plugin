---
name: nl-commitment-scorecard
description: "Score what Dutch ministers and cabinets formally committed to: classify each commitment's delivery status (Kept/Compromised/Stalled/Deferred/Broken/Not-yet-testable) with cited evidence, cross-checked against Rijksfinanciën budget appropriations and CBS outcome statistics. Use when the user asks what a minister promised vs delivered, wants a coalition-agreement scorecard, needs toezeggingen delivery tracked for a client brief, or wants a said-vs-done ledger. Needs a frozen, bounded commitment corpus: not a spot-check. Do NOT use for adversarial contradiction-hunting or angle-finding on a topic (→ nl-tensions), single-claim fact-checking (→ nl-claim-check) or open-ended topic or dossier monitoring (→ nl-policy-alerts)."
metadata:
  stromy-client-summary: "Check what Dutch ministers promised against what was actually delivered, with sources."
---
<!--
  GENERATED FILE — DO NOT EDIT.
  Owner:       scripts/sync-mcp-skill-stubs.py (via sync-on-mcp-skill-change.yml)
  Source:      MCPs/nl-gov-data/skills/nl-commitment-scorecard/SKILL.md
  This workflow pushes DIRECT to this repo's main — a local edit here will be
  overwritten or rejected non-fast-forward. Edit the source, push, then:
    gh workflow run sync-on-mcp-skill-change.yml -R stromy-org/stromy-org
  Hand-authored skill? Set `_local: true` in frontmatter instead.
-->

# Commitment scorecard (MCP-hosted skill)

This skill's full instructions are hosted on the `nl-gov-data` MCP server. Do not hardcode workflow logic locally — always fetch the live version from the MCP.

## Loading instructions

1. Read the main skill instructions:
   → call the `fs_read` tool on the `nl-gov-data` MCP with `path="skills/nl-commitment-scorecard/SKILL.md"`.

   **Read it to the end.** `fs_read` returns one page at a time. If the result's `next_offset_chars` is not null — or the returned text ends in a `<<< PARTIAL READ … >>>` block — the body is incomplete: call `fs_read` again with `offset_chars` set to that value and concatenate, repeating until it comes back null. Do **not** start work on a partial skill body. Hard rules and anti-patterns often sit in the final third, and a partial read fails silently — it looks like a complete skill.

2. Discover reference files (and any other skill assets), then read on demand:
   → call `fs_list` with `path="skills/nl-commitment-scorecard"` (and `path="skills/nl-commitment-scorecard/references"`),
   → call `fs_read` with `path="skills/nl-commitment-scorecard/references/<file>"`.

Follow the instructions returned by the MCP exactly.

## This MCP is the only correct path

Produce this skill's output **only** by following the live SKILL.md fetched above and calling the `nl-gov-data` MCP's own tools. Do **not** substitute a local or identically-named base skill from elsewhere, and do **not** invent your own output path. A locally-produced or unbranded artifact is **wrong output, not a fallback** — it bypasses the server-side brand and quality gates.
