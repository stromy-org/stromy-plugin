---
name: kit-media-monitor
description: "Manage your media monitor, the daily news digest: list, add, change, pause or stop following the people, companies and topics in it, set your own digest time, days and pause, search the last 14 days of stored headlines, undo a change, or ask Stromy for a new recipient or outlet. Use for 'follow <company> from tomorrow', 'stop following <topic>', 'send mine at 17:00', 'what is the monitor following' or 'undo that'. Not for parliament, legislative files or legislation alerts (use nl-policy-alerts or nl-monitor), a stakeholder analysis (use wf-stakeholder-analysis), brand data edits (use asset-editor) or one person's email (use kit-prospect-contact)."
metadata:
  stromy-client-summary: "Keep your daily news digest yourself: follow or stop following people, companies and topics, set your own digest time and days, search the last two weeks of headlines, undo a change, and ask Stromy for a new recipient or outlet."
---
<!--
  GENERATED FILE — DO NOT EDIT.
  Owner:       scripts/sync-mcp-skill-stubs.py (via sync-on-mcp-skill-change.yml)
  Source:      MCPs/toolkit-mcp/skills/kit-media-monitor/SKILL.md
  This workflow pushes DIRECT to this repo's main — a local edit here will be
  overwritten or rejected non-fast-forward. Edit the source, push, then:
    gh workflow run sync-on-mcp-skill-change.yml -R stromy-org/stromy-org
  Hand-authored skill? Set `_local: true` in frontmatter instead.
-->

# Media monitor (MCP-hosted skill)

This skill's full instructions are hosted on the `toolkit` MCP server. Do not hardcode workflow logic locally — always fetch the live version from the MCP.

## Before you start — this skill needs the `toolkit` connector

This skill's instructions live on the `toolkit` MCP, a sign-in connector the plugin bundles. Each user connects it once. Before step 1 below, check whether this conversation actually has the `toolkit` MCP's tools (`fs_read` / `fs_list`) available to call.

**If those tools are not present at all, STOP — and do not retry.** A missing tool is not a slow server: it means the connector is not connected yet, or not switched on for this conversation. Retrying cannot fix it. Tell the user plainly what to do, naming the connector:

> This needs the **Toolkit** connector, which isn't connected for this chat. Sign in once with your work account, in the place your assistant keeps it:
>
> - **Claude app:** open Customize, then Plugins, choose this plugin and open its **Connectors** tab. Click **Connect** next to **Toolkit** (if it says **Not added**, add it there first, or ask your workspace owner to), then make sure it is switched on for this conversation.
> - **Codex:** run `codex mcp login toolkit` (a browser window opens once).
> - **ChatGPT, Gemini, VS Code, Cursor or another assistant:** open its MCP or connector settings, find **Toolkit** and choose sign in or authenticate.
>
> Then ask me again.

Then stop and wait. Never fall back to a local or identically-named base skill, and never answer from your own knowledge instead — an unsourced answer is **wrong output, not a fallback**.

## Loading instructions

1. Read the main skill instructions:
   → call the `fs_read` tool on the `toolkit` MCP with `path="skills/kit-media-monitor/SKILL.md"`.

   **Read it to the end.** `fs_read` returns one page at a time. If the result's `next_offset_chars` is not null — or the returned text ends in a `<<< PARTIAL READ … >>>` block — the body is incomplete: call `fs_read` again with `offset_chars` set to that value and concatenate, repeating until it comes back null. Do **not** start work on a partial skill body. Hard rules and anti-patterns often sit in the final third, and a partial read fails silently — it looks like a complete skill.

2. Discover any other skill assets, then read on demand:
   → call `fs_list` with `path="skills/kit-media-monitor"`,
   → call `fs_read` with `path="skills/kit-media-monitor/<file>"`.

Follow the instructions returned by the MCP exactly.

## This MCP is the only correct path

Produce this skill's output **only** by following the live SKILL.md fetched above and calling the `toolkit` MCP's own tools. Do **not** substitute a local or identically-named base skill from elsewhere, and do **not** invent your own output path. A locally-produced or unbranded artifact is **wrong output, not a fallback** — it bypasses the server-side brand and quality gates.

## If the `toolkit` MCP is slow to respond

This server scales to zero to save cost, so the first call after an idle period wakes the container — typically ~10–30s, and up to ~1–2 min for a heavier image (media / browser tier). If `fs_read` or a tool errors with unavailable/timeout:

1. Tell the user the server is starting, then retry the same call — the call itself wakes the container.
2. Retry with a short backoff up to ~3 times.
3. Only if it is still unreachable after retries, STOP and report. Never downgrade to a local or base skill just to "get something out".
