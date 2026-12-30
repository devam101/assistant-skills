# Adaptive visual system and interaction patterns

The skill is a **design-and-implementation system**, not a fixed palette or an identical slide layout repeated for every task. Specific instructions supersede defaults. Start from the audience, material, content density, device and emotional tone.

## Default visual system: clean premium, adaptable

- Use clear visual hierarchy: meaningful page title, section headers, short captions, evidence labels; avoid oversized typography in dense dashboards.
- Prefer harmonious, readable typography, clear number styling (`font-variant-numeric: tabular-nums`), comfortable line lengths, controlled whitespace, and consistent alignment.
- Use balanced grids and card variation, not endless equal-height rectangles; show a distinct focal point per section.
- Apply depth purposefully: subtle surfaces, soft shadows, restrained gradients and elegant layering if appropriate. For formal print, remove gratuitous effects.
- Choose palettes based on intent: pastel and airy for calm narrative, crisp neutral for executive/analytic, high contrast for technical dark UI, and user-specified brand colors when required. Do **not** treat pastel as the default forever.
- Set reusable CSS tokens: `--background`, `--surface`, `--text`, `--muted`, `--accent`, `--accent-soft`, `--border`, `--shadow`, `--radius`, `--space-*`, `--chart-*`. Keep them easy to override.
- Use meaningful icons/diagrams and authorized image assets. If images are illustrative, mark them as illustrative and never conflate them with approved project outputs.

## Choose the interaction grammar by format

| Format | Narrative / layout | Interactions that should actually work |
| --- | --- | --- |
| Live presentation | Distinct chapters/frames, progressive reveal, minimal on-screen prose | Next/previous, arrow/home/end, fullscreen when supported, progress, chapter selection, optionally notes and media play/pause |
| Scroll presentation / story | Continuous thematic sections with transitions and visual anchors | Sticky progress, section navigation, reveal-on-view, media controls, optional pause motion |
| Analytical report | Summary first, inspectable evidence, supporting explanations and methodology | Filters, sorting, tooltips, definitions, drilldown and print, only where data supports them |
| Dashboard | KPI groupings, context windows, status taxonomy, normalized layout | Date/segment selectors, clear empty states, functional updates, current-data timestamp |
| Tutorial / explainer | Concept → analogy/diagram → guided steps → checks | Step controls, tab panels, focus/hover details, optional safe simulation |
| Timeline / roadmap | Time-ordered phases, dependency lanes, status | Time-range selection, milestone expand/collapse, legend, labelled uncertainty |
| Portfolio/media showcase | Selected real outputs, narrative captions, provenance | Gallery/detail overlay, media controls, keyboard-close, usage/source labels |
| Infographic | Dense ideas visually summarized, print-ready flow | Optional focus highlights and explanatory popovers; do not add complexity without benefit |

Never add controls merely for appearance. Every clickable-looking UI item should have a real, obvious result or should be visually non-interactive.

## Light and dark

- Build light or dark as specified. If both offered, use a prominent but unobtrusive toggle and ensure all surfaces/charts/overlays adapt. Support system preference when no initial mode was specified, then user choice; gracefully handle storage restrictions in local files.
- Light/dark is **not** simply CSS invert. Curate surface layers, borders, chart palette, photography treatment and contrast for each.
- Ensure body and tooltip text remains readable; inspect focus rings, muted text and chart axes on both themes.

## Motion and animation

- Animate for meaning: establish hierarchy, show changes/relationships, guide the eye, and convey state transitions.
- Continuous ambient movement can be used when explicitly requested (e.g., drifting soft shapes, low-intensity particles, animated connection lines), but keep amplitude restrained, GPU-friendly and free of layout thrashing.
- Use intersection-triggered reveals sparingly to prevent content being hidden in print, no-JS or screenshots. Critical information must remain accessible when JS fails.
- Respect `@media (prefers-reduced-motion: reduce)` and add pause/play control for prominent continuous motion. Avoid scroll hijacking and aggressive parallax.
- Animate counters only to **verified final values**; never use fake random fluctuations to make static data appear live.
- `requestAnimationFrame` is preferable for per-frame updates; CSS transforms/opacity preferable for ambient effects; clean up listeners in SPA implementations.

## Data visualization and metrics

- Start with the decision, then choose chart type: bar for category comparisons; line for time trend with real chronological spacing; stacked bar for compositions; scatter for relationships; funnel only when stages and denominators align.
- Show real labels, units, comparison base and time coverage. Avoid dual-axis confusion, truncated bars without explanation, decorative 3D and arbitrary progress percentages.
- For categories with many items, rank/scroll/search rather than shrinking text into illegibility. For zero or unknown values, explain whether that is a genuine zero, missing, or not applicable.
- For offline, prefer inline SVG/Canvas or locally bundled chart JS. If a chart requires a CDN, it is **not offline-ready** until the code is bundled.
- Maintain nonvisual access to numeric chart content through tables, captions or textual summaries. Use SVG accessible names and focusable controls where needed.
- Never infer publication, review approval or quality from a task status alone.

## Accessibility and responsiveness

- Use semantic landmarks and heading hierarchy; skip link; descriptive buttons; alt text; labels; keyboard focus visible.
- Treat modal/dialog menus and tooltips as interactive components with keyboard behavior; escape closes dialogs, focus returns appropriately.
- Allow readable text on mobile; prevent chart label clipping, giant banners and offscreen controls; test 320–390px width as well as 768px and desktop/projector 16:9.
- Ensure animations don't impair text reading; provide no-motion fallback and print CSS.
- Preserve critical information on small screens; reflow instead of only shrinking.

## Technical implementation guidance

- Prefer semantic HTML, CSS custom properties, and modern JavaScript with a small data model. Choose larger frameworks for complex component reuse and substantial state management—not for one static story.
- Use robust event handlers and real UI states. Format numbers/dates with locale-aware code, but don't change factual values or locale-specific dates without instructions.
- Do not inject untrusted text via `innerHTML`. Sanitize sourced markup and escape external text/attributes. Minimize external scripts; do not embed internal service credentials in HTML.
- Host actions, live data, search, form submission and analytics need an actual backend/authorized connector. A local static page cannot impersonate an online dashboard; label the mockup/snapshot honestly.
- Test the full user journey, not merely whether the first page loads.
