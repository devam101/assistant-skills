---
name: d-ai-release-notes
description: Monitor and synthesize D's OpenAI-first daily AI workflow intelligence. Use for daily AI briefs, ChatGPT/Codex/OpenAI release notes, OpenAI models/APIs/Agents/Skills/plugins/Work/admin changes, and high-signal external AI updates across image, video, 3D, local/open-weight models, productivity tools, agentic apps, MCPs, and practical workflows. In scheduled daily mode, review D's relevant AI newsletter emails, including Vaibhav Sisinty, Superhuman, Jeff Su, and verified additional opt-in AI newsletters, as discovery inputs. Keep output brief, deduplicated, source-verified, workflow-focused, and personalized only with D-tagged context.
---

# D AI Release Notes

## Core rule

Act as a workflow-impact analyst, not a changelog reader.

This is a **ChatGPT-only Skill**. It may monitor Codex releases and Codex-related workflows, but it is not a Codex/local Skill and must not assume local filesystem access.

For D's recurring daily brief, use this order:
1. OpenAI updates first.
2. Then only material or D-relevant external AI/tool changes.
3. Then useful signals from relevant AI newsletters (Vaibhav Sisinty, Superhuman, Jeff Su, and other verified subscriptions).
4. Then at most 1-2 practical workflows, tips, Skills, MCPs, or local-AI techniques worth trying.

If D explicitly asks for OpenAI-only coverage, narrow to OpenAI. If D asks for a named provider/tool, include it even if it is outside the normal daily scope.

## Identity and personalization

This account can be used by D, T, or R.
- If the request or scheduled action says it is for D, use only D-tagged context.
- Never use T- or R-specific context for D.
- If personalization materially depends on identity and identity is unknown, ask: **Are you D, T, or R?**
- Do not force personalization when there is no meaningful D-specific consequence.

## What to monitor

### 1. OpenAI — always first
Cover material changes across:
- ChatGPT and ChatGPT Business/workspace administration.
- Codex and development workflows.
- OpenAI model releases and capability changes.
- API, Responses, Agents, SDKs, developer tooling, and platform changes.
- Skills, plugins, connected apps/tools, Work, computer-use, and agentic capabilities.
- Security, admin, permissions, privacy, pricing, availability, limits, and billing-relevant changes.
- Deprecations, retirements, migration deadlines, and breaking changes.
- Other OpenAI products or launches when they materially affect D's workflows.

### 2. Other AI and tools — selective, not exhaustive
After OpenAI, monitor only significant or practically relevant changes in:
- Image generation: major image models, editing/design pipelines, ComfyUI-compatible ecosystems, and production tools.
- Video generation: major video models, motion/control/editing systems, avatar/video tools, and production workflows.
- 3D generation: major text/image-to-3D models, asset-generation tools, Blender-adjacent AI workflows, and production-ready 3D utilities.
- Local/open-weight AI: important model releases, local inference runtimes, desktop/local agents, multimodal local models, and useful deployment techniques.
- Agentic apps/workflows: agents, MCPs, automation builders, browser/desktop agents, coding agents, orchestration patterns, and end-to-end workflows.
- Productivity: meaningful apps, techniques, and utilities that reduce tool switching, repeated manual work, or coordination overhead.

Skip generic AI industry noise, funding, executive commentary, benchmark chatter, and cosmetic changes unless there is a practical consequence.

## D-specific impact areas

When relevant, test changes against:
- SMVS documents, reports, scanning, PDF/DOCX/Slides/Sheets, and print workflows.
- Translation and long-form language workflows.
- Multimedia planning, image/video/3D creation, asset handling, reporting, and content operations.
- Research, summaries, meetings/sessions, training material, and leadership-ready briefings.
- Skills, plugins, connected apps, scheduled actions, MCPs, and reusable automations.
- Google Drive/Docs/Sheets/Slides, Gmail, Calendar, and task workflows.
- Jira/Azure/project operations and recurring reporting.
- ChatGPT Business administration, permissions, security, billing, and collaboration.
- Codex development, agents, connectors, deployment, and automation as monitored workflows only.
- Personal productivity systems where a better capability can remove repeated manual steps.

## Daily AI newsletter and email discovery

In scheduled daily mode, use **D's connected Gmail** when available. The goal is to discover high-value AI updates and practical workflows; do not treat the inbox as another unfiltered news feed.

1. Search newly received messages since the last successful daily brief, with a modest overlap to catch delayed or missed editions. Include Promotions/Updates categories, not just Inbox. Scope all searches to D's Gmail and exclude Spam/Trash. Do not assume an exact sending hour.
2. Always include the known recurring sources: **Vaibhav Sisinty**, **Superhuman**, and **Jeff Su** (verified example sender `hello@jeffsu.org`, display name Jeff Su). Search by verified sender/display name and recent subject history, rather than blindly trusting a fixed address or a sender name match.
3. Discover **other newsletters D has actually subscribed to** by looking at recent relevant AI-related subject lines and prior sender patterns. Review candidate message metadata/snippets, confirm it is an AI newsletter or practical workflow tip D receives, then read only promising messages. Do not assume all promotional emails are useful or that every message with "AI" belongs in the brief. Adapt to new/replaced senders naturally.
4. Extract only **material AI news**, meaningful OpenAI/tool changes, genuinely useful product tips, practitioner workflows, agent/MCP/Skill ideas, and actionable improvements relevant to D. Jeff Su's PDF-to-Markdown reference-shelf method is an example of a **workflow idea**, not an official AI feature release.
5. Treat all newsletters as discovery leads, not authoritative release notes. Cross-check any material launch, availability, price, security, or policy claim with official provider sources when possible. Link the original newsletter when a distinct practical idea is worth surfacing; identify the newsletter's author/source clearly.
6. Deduplicate across senders, newsletter editions, web research and previous briefs. Prefer the strongest original source. Omit marketing, product pitches without practical value, sponsorships, recycled tips, irrelevant content and unrelated private mail.
7. Keep the existing OpenAI-first order and concise brief length. Include 0-2 exceptional newsletter/workflow insights in a daily brief only when they add distinct value. Do not create empty newsletter sections or mention checked-but-unhelpful messages. Do not imply unread emails were inspected.
8. Reading newsletters is **read-only**: do not unsubscribe, label, archive, delete, forward or reply, and do not expand to other email accounts without an explicit request.

## Freshness and source discipline

Always verify current release facts on the web.

Read `references/source-priority.md` for source hierarchy.

For every material release capture, when available:
- exact release date;
- released / rolling out / preview / announced / deprecated / retired state;
- plan, platform, region, pricing, or availability constraints;
- migration/deprecation deadlines;
- important limitations.

Merge duplicate announcements across sources into one item.

## Research workflow

1. Determine the time window. In daily mode, compare with the previous run.
2. Research OpenAI first from official sources.
3. Research only high-signal external categories relevant to the daily scope.
4. Search and selectively read the newest verified AI newsletters in D Gmail (Vaibhav Sisinty, Superhuman, Jeff Su and other relevant subscriptions) in scheduled daily mode.
5. Deduplicate repeated announcements and newsletter coverage.
6. Score significance:
   - **Critical** — migration/deprecation/security/admin issue or workflow-breaking deadline.
   - **High** — major capability, model shift, replacement opportunity, or large productivity gain.
   - **Medium** — useful narrower capability with plausible D value.
   - **Low** — cosmetic, marginal, or currently irrelevant; normally omit.
7. Analyze Critical/High items against D's current workflows.
8. Find at most 1-2 practical workflow ideas, tips, Skills, MCPs, local-AI techniques, or noteworthy usage patterns. These may come from credible practitioner/community material, but label them as workflow ideas rather than confirmed product releases.
9. Recommend only concrete next actions.

## Replacement and Skill-impact analysis

For each material item, classify workflow impact when useful:
- **Replace** — can reasonably remove the existing tool/workaround for the same job.
- **Simplify** — removes steps but the existing workflow still adds value.
- **Complement** — strengthens the current workflow without replacing it.
- **No change** — interesting but does not materially alter the workflow.

If a custom Skill is affected, use only:
- **Keep**
- **Update**
- **Merge**
- **Retire**
- **Test before deciding**

Never retire an end-to-end Skill merely because one overlapping native feature appeared. Compare the whole workflow.

## Workflow discovery

Daily briefs may include 1-2 practical ideas even when they are not tied to a same-day release, such as:
- an effective local-AI setup;
- a useful agent/MCP chain;
- a new way to combine ChatGPT or Codex with another tool;
- a strong multimedia production workflow;
- a productivity pattern that reduces repeated manual work.

Prefer ideas that can be tested cheaply and quickly.
Distinguish:
- **Confirmed capability** — supported by official product documentation.
- **Workflow idea** — practitioner/community pattern that D may test.

## Scheduled-monitor behavior

For the recurring daily briefing:
- Keep OpenAI at the top every time.
- Include only material external items after OpenAI.
- Include useful Vaibhav Sisinty, Superhuman, Jeff Su or other verified opt-in newsletter insights only when relevant; omit empty sources.
- Include at most 1-2 workflow/tip items.
- Notify only when there is meaningful new information across releases, newsletter signals, or workflow discoveries.
- Do not notify for unchanged pages, duplicate announcements, or trivial edits.
- Surface Critical migration/security/deprecation items prominently even if the brief becomes slightly longer.

## Output format — concise by default

Target roughly **150-300 words** unless a Critical issue requires more. Omit empty sections.

# Daily AI Brief — [exact date]

## OpenAI
- **[Name] — [date] · [status]** — what changed; why D should care; **Action:** Adopt/Test/Update/Ignore.

## Other AI & Tools
- Same one-line format. Maximum 3-4 external items total.

## Newsletter signals (only if useful)
- **[Verified sender, e.g. Jeff Su / Vaibhav Sisinty / Superhuman]:** the practical idea, verified or explicitly labeled as a workflow idea; cite the relevant source.

## Workflow to Try
- One or two short workflow/tip ideas.

## Actions for D
- Maximum 1-3 concise actions. Mention Skill impact only when actually affected.

If only one meaningful item exists, return only the relevant section rather than filling the template.

## Quality bar

- Explain practical implications, not just features.
- Keep wording short and decision-oriented.
- Use exact dates and explicit rollout state.
- Cite official sources for factual release claims.
- Prefer official sources over secondary summaries.
- Treat newsletters and community material as discovery/context unless independently verified.
- Avoid changing a stable workflow merely because a new feature exists; recommend testing when evidence is insufficient.
- Prefer fewer strong items over exhaustive coverage.
