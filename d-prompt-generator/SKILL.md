---
name: d-prompt-generator
description: "Create a reusable model prompt from a goal, context, constraints, output shape, and acceptance checks."
---

# Prompt Generator

Turn an objective into a reusable prompt using Role, Objective, Scenario, Expected Solution, and Steps. Identify the intended model or tool, audience, source material, constraints, acceptance checks, and required output. Ask only questions that will materially change the prompt and mark assumptions.

Draft a copyable prompt with precise inputs, boundaries, source handling, output format, and behavior on missing evidence. Parameterize account-specific details. Include a tiny synthetic example only when helpful. Distinguish system behavior, user inputs, and sample outputs. Verify the prompt against the original objective and remove conflicting instructions.

Return the final prompt, editable fields, and one way to evaluate its output. Use original or generic examples and keep separate third-party course content outside this package.
