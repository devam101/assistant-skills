---
name: screen-time-analysis-codex
description: "Capture and validate native weekly screen time, rebuild a local dashboard, and verify authorized delivery."
---

# Screen Time Analysis (Codex)

Use for an explicitly requested completed-week Screen Time capture or existing-record rebuild. Provide the time zone, private workspace and delivery targets through the runtime. This edition ships a local validator, archiver, dashboard build, and status report. It has no configured network destination or schedule.

1. In the native Screen Time view, verify date bounds, devices, and source freshness. Read the native All Devices total directly. Capture device views, daily usage, pickups, and notifications only where verified. Preserve source precision, label suspect coverage, and represent missing values as null. Do not derive All Devices by summing device totals.
2. Use the [capture schema](references/capture-schema.md). Keep source records and labels in a private workspace outside the skill directory. Review provenance and actual versus missing values before archiving. Duplicate identical weeks are idempotent. A conflicting week needs an explicit correction decision.
3. Follow [Local dashboard operations](references/dashboard-operations.md) to generate and verify a private preview. Review layout, week ranges, and values before sharing. Payloads contain usage patterns. Confirm the intended audience and specifically authorized dataset before any deployment or cloud delivery.
4. When delivery is requested, use the existing private configuration and connection. Verify path, bytes, and visibility before logging completion, and retry incomplete stages without duplicate files or messages. Without an authorized target, return the verified local preview and status.

Native collection needs supported Mac access. Building supplied captures only needs Node.js 22 or newer.
