# Meaning-first visual selection and chart integrity

## Start with the reader's question

| Reader needs to understand... | Preferred visual | Do not use when... |
| --- | --- | --- |
| Which category is larger and by how much? | Sorted horizontal bar chart with values | Categories do not have common numeric units |
| A paired A-vs-B result or relative contrast | Paired/diverging horizontal bars or labeled comparison strips | The numbers are conceptual labels without common scales |
| Distribution or percent composition | Stacked bars or compact proportion chart | Denominators differ or totals are unknown |
| Change across ordered time | Line chart, milestone timeline, slope chart | Time series is sparse, irregular or axes would mislead |
| Many cross-comparisons | Matrix/heatmap with accessible legend and labeled numbers | Visual exaggeration hides small differences or missing data |
| Alternatives, trade-offs, and criteria | Comparison matrix or decision scorecard | Values are subjective but would look objectively scored |
| Decision logic and conditional branches | Decision tree / flowchart | Decision outcomes are not actually defined |
| A sequential method or operational workflow | Numbered steps, arrows or swimlane diagram | Steps are flexible rather than procedural |
| Roles, responsibilities and handoffs | Swimlane / responsibility matrix | The source does not establish owners |
| Relationships, conceptual structure, evidence layers | Hierarchy tree / labeled concept diagram | Links are not supported by source text |
| Milestones, phases, developmental plan | Milestone timeline / roadmap | No dates or ordered phases are supported |
| Spatial/geographic facts | Map with source data | Geographic detail is incidental |
| Short key takeaways | Structured bullets or small paired callouts | More boxes increase clutter without helping learning |

## Quantitative chart contract

1. Extract the **actual values and their provenance** before building a chart. Keep numeric values in the document's editable tables or captions even when chart graphics are rasterized.
2. Label units, populations, period, base rate/denominator, series, and uncertainty. Align legend with actual color semantics.
3. For bar charts, start magnitude axes at zero. Use non-zero scales on line charts only when clearly labeled and justified. Do not truncate to dramatize small gaps.
4. Distinguish percentage-point differences from relative percent changes; distinguish descriptive self-report measures from validated psychometrics.
5. Avoid decorative 3D, unnecessary gradients and pie charts with numerous small slices.
6. Keep labels legible at the *actual printed size*; if large labels or data density cause crowding, select a wider figure, a table, or a multipanel view instead of reducing body fonts.
7. Provide caption, short narrative interpretation, source attribution, and reasonable alt-text description for every important figure.
8. Visual encoding must be understandable in grayscale and without reliance on color alone.

## Diagram contract

- Every node and arrow must express an actual proposition or relationship from the source, not invented causality.
- A decision tree must contain the condition and branches, or it is only a concept diagram (label it honestly).
- For a process, show entry, stages, feedback loops, and outputs without silently reordering steps.
- Shorten node labels while keeping a nearby key/legend or supporting bullets with necessary nuance.
- Avoid diagrams consisting of only colored rectangles copied from a paragraph; visually reveal dependencies, choices, contrasts, or paths.

## Document integration

- Introductory overview visuals go near section summaries; detailed charts go alongside analytical discussion; raw tables remain available near the chart or in a linked appendix.
- Fit charts and captions together; do not leave captions orphaned at a page bottom.
- Prefer a few accurate, integrated visuals to many repetitive illustrations. New figures should *replace* unnecessary prose where possible, not merely duplicate it while expanding the document.
- Keep each figure's text sized for the target page. A 12-pt caption does not rescue a chart with illegible 6-pt axis labels.
- In an editable Word document, image-rendered charts are acceptable when native editable charts are not reliable. Preserve source numbers as real table cells and identify the illustration as an embedded image rather than claiming it is fully editable.
- For documents about sensitive, high-stakes or protected subjects, do not use invented or decorative human images to substitute for evidence; prefer neutral explanatory diagrams and cited data.
