---
name: d-jira-azure-sync
description: "Preview and reconcile linked Jira and Azure DevOps work items within an approved project scope."
---

# Jira–Azure Sync

Use for an explicitly scoped comparison or repair of a Jira and Azure work-item mirror. Resolve the authorized organization, projects, link fields, source-of-truth rule, status and field mappings, and private runner settings. Keep authorization material in existing connectors or secret stores.

For mirrored items after intake, use the configured authoritative side. Verify stable cross-links before copying work-item titles, states, estimates, time records, or iteration fields. Jira intake is a separate operation. Deduplicate worklogs and preserve unrelated description text, comments, and ownership. Resolve missing mappings, stale pairs, conflicts, and pinned records before changing either side.

Start with a read-only diff grouped by create, update, skip, conflict, or potential removal. Show intended destinations and check for existing matches. Apply only separately authorized changes and verify both sides before retrying a partial operation. Do not activate schedules or run a missing runner. The existing private runner, mappings, and tests are separate from this edition.

The [empty mapping example](examples/mapping.example.json) illustrates private configuration. It contains no live IDs.
