# Historical Screen Time capture schema (version 1)

Save one JSON object per week; see [the synthetic fixture](../examples/synthetic-capture.json) for an example. Every missing metric is **null**, never zero. Use empty app/category arrays only with a gap explaining absent rows.

Required root fields:

- `schemaVersion: 1`, `isoWeek: "YYYY-Www"`, `start`, `end` (ISO calendar dates; native Monday through Sunday in the privately configured time zone).
- `capturedAt`: actual capture ISO timestamp/date, or null if unrecoverable; `sourceUpdatedAt`: exact native update string or null, with a gap if absent. Do not invent an absolute timestamp from a relative update label.
- `coverage`: `captured`, `partial`, or `suspect`. Captured means required source views were collected, not that Apple sync is proven complete.
- `gaps`: string array explaining missing fields/devices, date ambiguities, source rounding, suspect coverage.
- `provenance`: `kind`, `path` (capture reference), `reportUrl` (old verified report if applicable, otherwise null).
- `views`: each available view, keys `mac`, `ipad`, `phone`, `all`; exact native `name`. An All Devices native total is required for publication. Do not derive it by adding device views.

View fields:

- `total`, `average`: duration object or null. Duration object: `{ "raw": "3h 5m", "seconds": 11100, "precision": "displayed minutes" }`. Seconds normalize the displayed string, not unexposed exact duration. Retain seconds rather than truncating them to integer minutes.
- `daily`: seven duration objects/nulls in Monday–Sunday order, or null if whole series absent. Date of index i is start+i days.
- `pickups`, `notifications`: seven integer counts/nulls in Monday–Sunday order, or null.
- `pickupsTotal`, `notificationsTotal`: integer/native total, or sum of verified daily integer values if all seven exist; otherwise null. Document which source supplied it in `rawCapture`.
- `categories`: `{name, duration}` array; native labels exactly preserved.
- `apps`: `{name, bundle: string|null, row: 1-based integer, duration}` array. Preserve bundle IDs and unresolved duplicate rows; never guess identities or category attribution.
- `firstUse`, `notificationApps`: native `[label, count]` arrays or null. Aggregate first-use count remains unavailable when UI does not show it.
- `rawCapture`: original strings, chart accessibility descriptions, displayed pickup/notification averages, per-view update labels, native dates and field-level source/status notes. Record chart series summaries as raw evidence only, never as daily totals.

Validation must confirm dates/ISO week, device names, nonnegative duration/counts and raw-normalized correspondence. Count sums reconcile where seven values exist; document any native mismatch. Native weekly duration remains authoritative even when displayed daily/category sums differ through rounding. Gaps and suspect days remain visible throughout historical analysis.
