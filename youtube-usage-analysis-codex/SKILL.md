---
name: youtube-usage-analysis-codex
description: "Audit private Google Takeout inputs, calculate usage trends, and review the local dashboard publication workflow."
---

# YouTube Usage Analysis (Codex)

Use on request for YouTube or YouTube Music usage analysis from authorized local Google Takeout exports. Provide the private source location, workspace, time zone, expected export window, and any existing dashboard project through runtime configuration. No account, site, notification target, or schedule is preset.

## Input and coverage

1. Resolve the requested reporting period and inspect the export manifest. Preserve original Takeout files. Identify watch history, music history, and subscriptions where present. Audit archive files, overlap, date bounds, and unparsed entries. Select a verified baseline that has comparable coverage.
2. Parse supported export formats and keep watch, music, and subscription data separate. Normalize timestamps using the configured time zone and deduplicate overlapping exports using recorded event evidence. Keep unavailable metrics distinct from zero, label incomplete months, and do not infer unexported viewing durations.
3. Produce per-window and monthly event counts, distinct activity days, counts per active day, and period-over-period comparisons when valid. Define session gaps, short-consumption signals, and channel-discovery heuristics in the report. Treat inferred session or discovery signals as estimates, not watch-time measurements. Report subscription activity separately and avoid publishing raw histories or identified channels without explicit direction.
4. Reconcile headline counts with parsed events and disclose partial windows, missing exports, and format limitations. Return private tables or charts and a source audit. With no export available, give the input checklist and mark analysis pending.

## Optional dashboard and delivery

Use the privately configured dashboard project if one already exists. Review the actual project dependencies and publishable manifest before building. Use synthetic samples for public examples. For any specifically authorized publishing task, allowlist aggregated outputs, check for private paths, account references and metadata, and verify the destination and readback. Build and inspect locally if permitted. The workstation-specific handover builder and deployment files are separate and may contain private data. Without the project or destination, provide the analysis and mark dashboard refresh or handover pending.

The [input contract](references/input-contract.md) provides a minimal synthetic shape and coverage checks.
