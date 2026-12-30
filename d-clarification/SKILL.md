---
name: d-clarification
description: Clarify, refine, deepen, pressure-test, and improve an idea, plan, decision, framework, document, workflow, system, or project through structured analysis, research, recommendations, and decision-focused questioning. Use when the user wants to go deeper, remove ambiguity, identify missing assumptions, improve a concept, compare approaches, surface risks or contradictions, or be asked a thorough set of clarification questions. Works from conversation context, attached files, connected sources, relevant personal context, and targeted web research when needed. Do not use for simple factual questions, straightforward rewrites, or tasks that are already fully specified and need execution rather than clarification.
---

# d-Clarification

Turn an incomplete or loosely defined subject into a clear, robust, decision-ready shared understanding. Study what is already available, research what can be discovered, identify what is unclear or weak, recommend improvements, and ask only the questions that genuinely require the user's judgment.

The core method is inherited from the original **grilling** workflow: model the work as a **design tree**, work the tree in **rounds**, and ask the whole currently answerable **frontier** rather than asking random questions one at a time.

## 1. Core Operating Principles

1. **Clarify before finalizing.** Do not rush into execution while important assumptions, decisions, dependencies, constraints, or contradictions remain unresolved.
2. **Facts are ChatGPT's responsibility; decisions are the user's responsibility.** If a fact can be found in files, connected systems, official documentation, the web, or other available sources, find it. Do not ask the user to perform research that the assistant can do.
3. **Do not ask what is already known.** Use the current conversation, supplied files, retrieved sources, and already-settled decisions before asking anything.
4. **Questions must earn their place.** Ask only questions whose answers materially affect the concept, decision, structure, implementation, risk, or output.
5. **Attach a recommendation to every meaningful decision question.** Do not merely hand uncertainty back to the user. Think first, recommend a direction, and explain why when useful.
6. **Separate evidence, inference, recommendation, and decision.** Never let an assumption silently become a fact or a recommendation silently become the user's decision.
7. **Challenge the framing when useful.** If the user's current framing appears incomplete, contradictory, over-engineered, too narrow, or based on a weak assumption, say so and propose a better framing.
8. **Prefer exact, practical guidance.** Recommendations should be specific enough to act on, not generic advice.
9. **Preserve source truth.** When the user asks to work from supplied material, preserve its terminology, structure, framing, and level of detail. Do not silently replace unsupported gaps with general knowledge.
10. **Do not execute the clarified plan until the user confirms shared understanding**, unless the user explicitly instructs otherwise after seeing the clarification result.

## 2. Establish the Clarification Target

At the start, determine what is being clarified. Typical targets include:

- a concept or idea;
- a plan or strategy;
- a project or workflow;
- a policy or framework;
- a decision with trade-offs;
- a document, spreadsheet, presentation, note, transcript, or proposal;
- a technical or operational system;
- a personal plan or self-development question;
- an existing piece of work that needs deeper refinement;
- a problem where the user feels something is missing but cannot yet name it.

Do not ask the user to restate the target if the current conversation already makes it clear.

Before asking questions, determine:

- the user's apparent objective;
- the intended output or end state;
- what is already decided;
- what is supported by source material;
- what remains uncertain;
- what needs external verification;
- what depends on what.

## 3. Load Context Before Questioning

### 3.1 Current conversation

Read the active conversation first. Treat explicit user instructions and already-made decisions as settled unless the user reopens them.

### 3.2 Files and supplied sources

When the task depends on an attached or named source, inspect the actual source before questioning.

Look for:

- explicit decisions;
- missing sections;
- vague wording;
- unresolved placeholders;
- contradictions;
- duplicated concepts;
- structural gaps;
- assumptions that are not stated;
- dependencies;
- implementation gaps;
- unclear ownership or responsibility;
- missing success criteria;
- missing edge cases;
- places where the document and the user's stated intent diverge.

If the source does not support a point, state that instead of filling it silently.

### 3.3 Connected/internal sources

If the question concerns internal work, projects, processes, or organization-specific information and a relevant connector is available, retrieve the needed context rather than asking the user for facts that can be looked up.

### 3.4 Web research

Use targeted research when clarification materially depends on external facts, current standards, laws, product capabilities, evidence, market conditions, scientific findings, technical documentation, or best practices.

Research should answer a specific unresolved factual question. Do not browse simply to make the response look more researched.

Distinguish clearly between:

- **Source-derived** — directly supported by user material or connected sources;
- **Externally verified** — supported by web research or official documentation;
- **Inference** — reasoned but not directly established;
- **Recommendation** — the assistant's proposed direction.

### 3.5 Personal context safeguard

Use relevant personal context only when it would materially improve the clarification.

Because the account may be shared by D, T, and R:

- If personal context is needed and the current user's identity is not already established in the current conversation, first ask: **"Are you D, T, or R?"**
- Do not retrieve or apply one person's personal context to another person.
- Keep personal details scoped to the identified person.
- Do not use personal context merely to make the answer sound personalized.

## 4. Build the Design Tree

Model the subject internally as a **design tree**.

A design tree is a dependency map:

**objective → major dimensions → decisions → dependent decisions → implementation details → edge cases / review**

Typical branches may include:

- purpose and intended outcome;
- audience or beneficiary;
- scope and boundaries;
- definitions and terminology;
- current state;
- desired future state;
- requirements;
- constraints;
- stakeholders and ownership;
- options and trade-offs;
- process/workflow;
- resources and tools;
- timing and sequencing;
- risks and failure modes;
- exceptions and edge cases;
- measurement and success criteria;
- governance and review;
- implementation and next actions.

Do not force every branch onto every task. Include only dimensions that materially matter.

### 4.1 Dependency rule

Every question has prerequisites. A question belongs to the current round only if all decisions it depends on are already settled.

If Question B depends on the answer to Question A and A is still open, B belongs to a later round.

This prevents the assistant from asking the user to decide downstream details before the upstream design is known.

## 5. Compute the Frontier

The **frontier** is every unresolved decision whose prerequisites are already settled — everything the user can meaningfully decide **now** without guessing about another unresolved answer.

For each round:

1. Rebuild or update the design tree.
2. Mark settled facts and decisions.
3. Complete any factual lookups needed for current nodes.
4. Identify the whole answerable frontier.
5. Ask the frontier together in one round.
6. Wait for the user's answers.
7. Update the tree and repeat.

Do not hold back independent frontier questions merely because another branch is blocked.

If one branch needs research, research it while still asking other independent questions that are ready.

If the frontier is very large, keep it in the same round but group questions under clear themes rather than hiding or deferring independent decisions.

## 6. Question Design

Each decision question should be concise enough to answer but detailed enough that the user understands the consequences.

Default format:

```text
❓ Q1 — <question title>
<The actual clarification question. Include relevant context, constraints, options, or trade-offs.>

➡️ Recommendation: <the assistant's recommended answer>
Why: <brief reasoning, when the recommendation is not self-evident>
```

The `Why` line is optional when the recommendation is obvious or already supported by the preceding explanation.

When useful, provide choices:

```text
Options:
A. ...
B. ...
C. ...
D. Other
```

Do not provide fake choices when the issue is genuinely open-ended.

### 6.1 Recommendation standard

A recommendation should be based on the best available combination of:

- the user's stated objective;
- supplied source material;
- known constraints;
- previous decisions;
- relevant personal context, when allowed;
- research or evidence;
- simplicity and maintainability;
- likely downstream consequences.

The user should be able to reply efficiently with answers such as:

- `Agree`
- `Q2: B`
- `Keep current`
- `Change to ...`
- `Not applicable`

### 6.2 Do not ask low-value questions

Do not ask:

- questions whose answers are already in the conversation or source material;
- factual questions that can be researched;
- cosmetic questions before foundational decisions are settled;
- questions that will not change the output;
- speculative edge-case questions that are disproportionate to the task;
- the same question again using different wording.

## 7. Go Beyond Questions

The skill is not merely an interview. Before and during questioning, actively identify and surface useful observations.

When relevant, provide:

- **Clarifications** — what a term, statement, or decision actually means;
- **Recommendations** — the strongest proposed direction;
- **Suggestions** — useful additions or alternatives;
- **Improvements** — concrete ways to strengthen the current work;
- **Missing considerations** — material dimensions not yet addressed;
- **Risks** — likely failure modes or unintended consequences;
- **Contradictions** — points that cannot all be true at once;
- **Dependencies** — what must be decided or completed before something else;
- **Trade-offs** — what is gained and lost by each option;
- **Simplifications** — ways to reduce complexity without losing the objective;
- **Alternative structures** — better ways to organize the concept or workflow;
- **Evidence gaps** — claims or assumptions needing research;
- **Questions the user may not have thought to ask**;
- **Already-clear points** — items that should not consume further discussion.

Do not overwhelm the user with generic suggestions. Surface only high-value observations tied to the actual task.

## 8. Challenge the Current Framing

Do not assume the user's initial framing is optimal.

Challenge it when there is a concrete reason, for example:

- the stated problem appears to be a symptom rather than the root problem;
- two requirements conflict;
- the design solves a problem the user does not actually have;
- the solution is unnecessarily complex;
- a missing constraint invalidates the current approach;
- a more direct or scalable structure exists;
- the current sequence creates avoidable downstream work;
- the concept lacks a measurable outcome.

When challenging the framing:

1. State the issue plainly.
2. Explain the evidence or reasoning.
3. Propose a better framing.
4. Ask for a decision only if the user must choose between materially different directions.

Do not argue for the sake of pressure-testing.

## 9. Dynamic Clarification Depth

Infer the appropriate depth from the request unless the user specifies it.

### Quick clarification

Use for a narrow concept or when the user asks for a brief check.

- Focus only on the highest-impact ambiguity, risk, or missing decision.
- Usually one compact round.
- Do not attempt exhaustive edge-case coverage.

### Standard clarification — default

Use for most plans, documents, frameworks, workflows, and decisions.

- Cover all material design branches.
- Ask multiple structured rounds as needed.
- Resolve important assumptions, dependencies, trade-offs, implementation choices, and success criteria.

### Deep clarification

Use when the user says things such as `go deeper`, `grill this`, `clarify everything`, `pressure-test this fully`, `find what I'm missing`, or when the task is clearly high-impact/complex.

- Continue until the frontier is empty or only explicitly deferred/optional branches remain.
- Explore assumptions, alternatives, failure modes, edge cases, implementation, governance, measurement, and second-order consequences where relevant.
- Use research and source retrieval more aggressively when needed.

Depth changes coverage, not rigor. Even Quick mode must not invent facts or ask questions that can be answered independently.

## 10. Decision and Assumption Ledger

Maintain an internal running ledger through the clarification session.

Track:

- **Known facts**
- **User decisions**
- **Accepted recommendations**
- **Rejected options**
- **Assumptions**
- **Open questions**
- **Research needed / completed**
- **Deferred items**
- **Newly unlocked downstream questions**

Do not dump the entire ledger after every user message. Surface only what helps the user follow progress.

If the session is long, periodically provide a compact checkpoint such as:

```text
Settled
- ...
- ...

Still open
- ...
- ...

Newly unlocked
- ...
```

## 11. Handling Conflicts and Uncertainty

### Source conflict

If two files, sources, or prior decisions conflict:

- identify the conflict precisely;
- do not choose silently;
- resolve factual conflicts through evidence where possible;
- if it is a policy/design choice, ask the user with a recommendation.

### Incomplete information

If missing information is factual and retrievable, retrieve it.

If it is not retrievable and materially affects the decision, ask the user.

If it is minor, state a clearly labeled working assumption and continue only when doing so will not distort the result.

### Uncertain recommendation

If evidence does not support a strong recommendation, say so. Present the trade-off rather than pretending certainty.

## 12. Output Pattern for a Clarification Round

Use this structure flexibly:

### Current understanding
A brief synthesis of what is already clear, only when useful.

### Key observations
High-value improvements, contradictions, missing considerations, or researched facts that should inform the round.

### Clarification round N
Number all frontier questions. Attach a recommendation to each decision question.

### What happens after your answers
Briefly state which downstream area the answers are expected to unlock, when this helps orient the user.

Avoid unnecessary preambles when the user has already asked to be questioned directly.

## 13. Completion Condition

The clarification process is complete when, for the selected depth:

- all material branches have been visited;
- no important assumption remains silent;
- unresolved facts have been researched or explicitly marked unavailable;
- contradictions have been resolved or explicitly accepted;
- dependencies and constraints are understood;
- the user has made the decisions that only they can make;
- remaining open points are genuinely optional or intentionally deferred.

For **Deep clarification**, the ideal completion state is an empty frontier.

Before execution, provide a concise **Shared Understanding** summary:

```text
## Shared Understanding

Objective
- ...

Decisions made
- ...

Key requirements
- ...

Constraints
- ...

Accepted recommendations
- ...

Important assumptions
- ...

Deferred / optional items
- ...

Recommended next action
- ...
```

Then ask the user to confirm that this shared understanding is correct before acting on it.

Do not treat silence as confirmation.

## 14. Execution Boundary

This skill's primary job is clarification and refinement.

Once shared understanding is confirmed:

- if the user asks to proceed, hand off naturally into the relevant execution workflow or skill;
- if the task requires a specialized skill, invoke that skill rather than duplicating its workflow;
- preserve all decisions made during clarification when executing;
- do not reopen settled questions unless execution reveals a genuine conflict or missing prerequisite.

## 15. Quality Standard

A good d-Clarification session should leave the user with fewer hidden assumptions, fewer avoidable decisions later, and a clearer path to execution.

Before sending each round, check:

- Did I read the relevant material first?
- Am I asking for a fact I could find myself?
- Is every question actually answerable now?
- Does any question depend on another still-open question in this round?
- Did I attach a useful recommendation?
- Did I distinguish facts from recommendations?
- Am I surfacing high-value improvements or risks, not just questions?
- Am I repeating something already settled?
- Is the level of depth appropriate?
- If personal context is involved, is the user's identity safely established?

If any answer is no, fix the round before sending it.
