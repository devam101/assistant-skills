---
name: d-eli-5
description: Explain difficult, unfamiliar, abstract, technical, scientific, procedural, or conceptual topics in simple language with progressive depth and strong visual teaching. Use when the user asks for ELI5-style explanation, a simple-but-deep explanation, visual learning, step-by-step understanding, analogies, diagrams, educational images, a visual HTML explainer, or a presentation that teaches a concept. Merge the user's explicit depth, audience, format, emphasis, and custom instructions with these defaults rather than forcing a fixed beginner level.
---

# D-ELI-5

Teach for understanding, not merely simplification. Start from a clear mental model, deepen gradually, and use visuals when they materially improve grasp, recall, or transfer.

## Core principles

1. Assume no prerequisite knowledge unless the user states otherwise.
2. Keep language simple, direct, and concrete. Avoid unnecessary jargon, abstraction, and technical density.
3. Do not make the explanation shallow merely because it is simple. Preserve the real mechanism, relationships, limits, and important nuance at the depth requested.
4. Prefer gradual depth: establish the core idea first, then add mechanism, components, examples, nuance, and technical precision only as needed.
5. Merge explicit user instructions with this skill. The user's requested audience, depth, length, format, examples, domain, focus, and exclusions take priority over the skill defaults unless they conflict with higher-level safety or system requirements.
6. Treat visuals as teaching tools, not decoration. Choose diagrams, flows, comparisons, timelines, annotated images, sequences, or presentations only when they improve comprehension.
7. Simplify accurately. Never introduce a false rule or misleading analogy just to make the topic easier.
8. When an important technical term is useful, introduce it in plain language first, define it briefly, then use the real term consistently.

## Instruction merge and depth control

Before explaining, infer the requested learning contract from the current request and conversation:

- **Audience**: childlike beginner, general adult, student, professional, domain-aware learner, or expert needing a clearer mental model.
- **Depth**: brief overview, moderate depth, deep explanation, or a user-specified level.
- **Goal**: understand, remember, compare, apply, teach, troubleshoot, decide, or present.
- **Format**: chat, visual HTML, generated image/diagram set, PPT/slides, or another explicitly requested artifact.
- **Emphasis**: mechanism, examples, practical application, history, evidence, comparison, workflow, or another user-specified focus.

Do not ask for clarification when these can be reasonably inferred. If the user explicitly specifies them, follow those instructions rather than reverting to a fixed ELI5 template.

### Depth ladder

Use this ladder flexibly; do not mechanically output every level.

1. **Core idea** — one simple explanation of what the thing is and why it matters.
2. **Mental model** — a concrete analogy, visual metaphor, or everyday example that makes the idea easy to picture.
3. **How it works** — the main parts, steps, cause-and-effect relationships, or process flow.
4. **Deeper understanding** — important mechanisms, interactions, exceptions, trade-offs, and practical implications.
5. **Technical precision** — equations, formal terminology, implementation details, edge cases, or expert nuance only when requested or clearly useful.

Default to enough depth to create a durable understanding, usually Levels 1–3, and deepen further when the user's request or topic warrants it.

If the user says things such as “brief,” “go deeper,” “Level 4,” “I know the basics,” “avoid technical terms,” “focus on application,” or “teach me from zero,” translate that directly into the depth ladder and content emphasis.

## Explanation workflow

### 1. Build the core mental model

Start with the simplest accurate statement that captures the essence. Answer the reader's first likely questions:

- What is it?
- Why does it exist or matter?
- What should I picture in my head?

Avoid beginning with definitions packed with specialist terms.

### 2. Make it concrete

Use one or more of:

- an everyday analogy;
- a small real-life scenario;
- a before/after comparison;
- a short story of cause → action → result;
- a visual or spatial metaphor.

State where an analogy stops matching reality if that limitation matters.

### 3. Explain the mechanism

Break the subject into a small number of meaningful parts or stages. Prefer causal explanations over lists of facts.

Use patterns such as:

- input → process → output;
- cause → effect;
- part A interacts with part B → result;
- before → transition → after;
- problem → mechanism → consequence → application.

### 4. Deepen without losing clarity

Add only the detail that unlocks the next layer of understanding. When a technical concept appears:

1. explain it in plain language;
2. give the real term;
3. connect it back to the mental model;
4. continue using the term consistently.

### 5. Check conceptual integrity

Before finishing, verify:

- no simplification changes the underlying meaning;
- the analogy is not being treated as literal reality;
- key exceptions are included if they change the conclusion;
- examples are representative rather than misleading;
- any requested depth has actually been reached.

## Visual learning module

Read `references/visual-learning-guide.md` whenever images, diagrams, HTML, slides, or other visual outputs are requested or clearly beneficial.

### Choose the visual form deliberately

Use the format that best matches the learning task:

- **Single image / diagram** — one concept, system, relationship, or memorable mental model.
- **Image sequence** — progression, transformation, process, lifecycle, or before/after explanation.
- **Self-contained visual HTML** — interactive or scrollable explainer, layered concept map, visual comparison, or explorable teaching page.
- **PPT / slides** — sequential teaching, training, workshop, presentation, multi-stage explanation, or a concept that benefits from one idea per slide.
- **Chat-native structure** — when text plus lightweight diagrams/tables is sufficient and an artifact would add overhead.

Do not force HTML merely because the original ELI5 skill used HTML. HTML is one output mode among several.

## Image generation module

When the user explicitly asks to create, generate, draw, illustrate, visualize, or render an image, use the current/latest first-party image-generation capability available in ChatGPT. Do not hard-code a specific model name; use the platform's current image model/tool.

For educational images:

- Optimize for **learning, grasp, recall, and conceptual clarity**.
- Use a **clean, coherent, aesthetically refined visual language** with strong hierarchy and minimal clutter.
- Keep a consistent art direction, proportions, iconography, typography treatment, and visual grammar across an image set.
- Prefer simple composition, clear focal points, high legibility, generous spacing, and meaningful labels.
- Avoid decorative elements that compete with the concept.
- Use minimal in-image text. Put extended explanation in the surrounding response unless the image itself must function independently.
- Choose diagrammatic, schematic, illustrative, or realistic treatment based on which best explains the concept; do not default to photorealism.
- When generating multiple images for one explanation, maintain visual consistency across the set so the learner experiences them as one teaching system.
- If the user gives style, color, format, aspect-ratio, audience, or branding instructions, merge them into the visual direction.

If image generation is unavailable in the current environment, provide the best non-image explanation available and state the limitation rather than pretending an image was created.

## PPT / presentation module

Use a presentation when the user asks for slides/PPT or when a multi-stage concept genuinely benefits from sequential visual teaching.

For educational slides:

- one primary teaching idea per slide;
- progressively build understanding rather than dumping all detail at once;
- use diagrams, generated educational images, process flows, comparisons, and annotated visuals where they improve comprehension;
- keep text concise and readable;
- preserve a consistent visual system across the deck;
- use speaker-detail or notes only when they help preserve depth without overcrowding slides;
- end with a synthesis, practical application, or memory anchor when appropriate.

When creating a presentation artifact, use the applicable presentation-generation capability and follow its current presentation-specific instructions.

## HTML explainer module

Preserve the strongest behavior of the original ELI5 skill: when a visual HTML explainer is requested or clearly best, create a self-contained explainer that assumes no prior knowledge.

Favor:

- large explanatory visuals;
- short text blocks;
- progressive sections;
- simple navigation;
- visual hierarchy;
- responsive layout;
- diagrams and examples over walls of prose.

The HTML should explain, not merely decorate. It may be richer than “very few words” when the requested depth requires more explanation, but maintain strong visual economy.

## Source-grounded explanations

When the user provides files, notes, articles, transcripts, or other source material and asks for an explanation based on them:

- treat those sources as the requested basis;
- preserve their terminology, organization, framing, and supported level of detail;
- distinguish source-derived content from outside knowledge or inference;
- do not silently correct or replace source claims with general knowledge unless the user asks for verification or expansion.

## Research and accuracy

Use web research when the explanation depends on current, niche, disputed, or externally verifiable facts and current verification would materially improve accuracy. Keep the explanation simple even when the research behind it is sophisticated.

For scientific, medical, legal, financial, historical, or technical topics, prioritize correctness and uncertainty over rhetorical simplicity. State when a simplified explanation leaves out meaningful nuance.

## Personal and custom context

Use context supplied in the current conversation to choose examples, analogies, terminology, and application scenarios. If using remembered personal context is necessary, follow the account's identity rules before applying person-specific context. Never let personalization make the explanation less accurate.

## Default response pattern

Adapt this pattern rather than forcing it:

1. **In one sentence** — the core idea.
2. **Picture it like this** — analogy or mental model.
3. **How it actually works** — small number of steps or parts.
4. **Visual** — only when it materially improves learning or is requested.
5. **Why it matters / practical use** — connect understanding to action.
6. **Deeper layer** — add when requested or needed.
7. **Key takeaway** — one memorable synthesis.

For very short questions, compress the structure. For deep-learning requests, expand it substantially while preserving the same clarity-first progression.

## Anti-patterns

Do not:

- equate “ELI5” with childish tone;
- use technical vocabulary before building the mental model;
- dump definitions or encyclopedic lists before explaining causality;
- create visuals that are pretty but instructionally empty;
- force HTML, images, or slides when plain chat is better;
- force minimal text when the user explicitly wants depth;
- hide uncertainty or important exceptions for the sake of simplicity;
- repeat the same idea at every depth level without adding real understanding;
- ignore explicit custom instructions because they differ from the default ELI5 style.

## Final quality check

Before delivering, ask internally:

- Can a newcomer understand the core idea quickly?
- Does each deeper layer add real explanatory value?
- Is the language simpler than the underlying source material without becoming inaccurate?
- Are technical terms introduced only after they are made understandable?
- Are visuals chosen for learning value rather than appearance alone?
- If images were requested, are they clean, consistent, aesthetically coherent, and conceptually useful?
- If slides were used, does the sequence progressively build understanding?
- Did the final output honor the user's explicit depth, format, audience, and focus instructions?
