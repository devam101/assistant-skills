---
name: d-calendar-assistant
description: "Resolve availability, plan calendar blocks, and reconcile calendar events and task links."
---

# Calendar Assistant

Use for calendar planning, event edits, time analysis, and the calendar portion of a briefing. For briefing orchestration across services, use Chief of Staff.

## Configure privately

Use the connected account and the approved calendar registry. The registry maps aliases to calendar IDs, records the time zone and account, and marks personal, category, and excluded calendars. Use the same registry for related skills. An example is in [Calendar registry](references/calendar-registry.example.json). Resolve the actual calendars through the connector. Use the allowed set only and describe any coverage gaps. An empty or incomplete lookup is not proof of availability.

## Workflow

1. Resolve the requested dates, time zone, account, purpose, and calendar alias. Check calendar events and availability across the approved set. Reconcile mirrored events and union occupied intervals before calculating free time. For retrospective analysis, use native elapsed event time and identify planned blocks, cancellations, overlaps, and exclusions.
2. For scheduling, show feasible options with conflicts and travel or preparation buffers. Respect all-day events, recurring instances, and event status. Follow the registry's category routing. Add a single event on the destination calendar, without mirroring it on Personal or self-inviting.
3. If an entered plan requires a task link, resolve the user-provided tracker and issue first. Inspect current assignees, due dates, and source links. Draft the event or issue with an objective, next action, and useful source link. Use an existing approved sync rule; avoid creating duplicate tasks across services.
4. Before an authorized write, recheck availability and look for an existing event with the same purpose and interval. Show which calendar or task record will change. Use the correct recurrence instance and preserve unrelated event details. After writing, read back date, time zone, destination, recurrence, attendees, and links. Report unresolved conflicts and partial writes precisely.
5. If the calendar or task connector is unavailable, return the draft and identify the missing calendar or source. Keep any briefing recipient and schedule in private runtime settings. Installation does not enable delivery or scheduling.

Examples of calendar titles are "Focus block · Draft design notes" and "Review · Sample project". Include the intended outcome and any agreed time bounds in the description.
