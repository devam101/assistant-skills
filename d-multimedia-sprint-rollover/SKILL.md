---
name: d-multimedia-sprint-rollover
description: "Review and apply a scoped Azure sprint rollover using the verified iteration and configured mapping."
---

# Multimedia Sprint Rollover

Use for an explicitly requested Azure DevOps sprint rollover. Configure the organization, project, team, authorized iterations, parent projects, task-title rules, eligible statuses, and assignee scope privately. Keep any local runner and notification targets in that same configuration.

1. Resolve the actual old and new iterations from Azure. Check both the department-level recurring stories and the individual task scope when requested. Apply only the configured title conventions and allowed source states. Inventory eligible items and destination stories, preserving source references.
2. Plan the exact moves, copies, or closures. Check for existing destination items using canonical parent and source references plus the configured naming rules. Distinguish recurring work from tasks that have genuinely carried forward. Do not infer a status transition from a matching title alone.
3. Present an idempotent preview with counts, exceptions, and ambiguous mappings. Apply only the authorized changes. Read back iteration, title, parent, state, assignee, and links. If a run was interrupted, reconcile the live state before retrying.
4. An already configured local runner may be used after preview and authorization. If the runner or credentials provided by the existing connector are unavailable, return the proposed changes and identify the blocked writes. Keep any reporting or optional reminder workflow separate from the rollover itself.

Department reports and the separate stand-up skill are outside this workflow.
