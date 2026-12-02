# Levers — the universal layer

These levers apply to every document an agent consumes. They decide whether a line earns its place. Read them before drafting; apply them again in every prune pass.

## The reader is an agent

- Point the agent at the result: what is wanted and how a good result is recognized (goal over procedure).
- Every line must change what the agent does. A line that changes nothing is a no-op.
- Specify only what a capable model would not do reliably on its own—encode real domain craft and non-obvious failure modes, not generic lectures.
- Give goals, constraints, and completion criteria. Leave the method to the agent's judgment unless order itself is the point.

## Pointers and branches

- A **context pointer** is a line in always-loaded material (a skill description, an `AGENTS.md` index line) that names material outside the context and the condition to reach it.
- Front-load the pointer: the first words do the triggering. One trigger per distinct branch; collapse synonyms.
- Cut from the pointer what the target document already states.

## The two loads

- **Context load:** the cost of always-loaded lines (`AGENTS.md`), paid on every turn whether a line fires or not. Keep always-loaded rules lean and push specialized workflows behind skill pointers.
- **Cognitive load:** the cost on the human of knowing which file to open or maintain. Spend it where human judgment matters; remove it where it does not.

## Information hierarchy and disclosure

- Every document carries, at minimum: when it fires (or what folder it governs), what to achieve or respect, and how the result is verified.
- **Progressive disclosure:** keep the top file legible; push branch-specific depth into `references/` files loaded on demand.
- **Co-location:** keep a concept's rule and its caveats under one heading.
- **Completion criteria:** where a document has steps, every step ends on a checkable condition so the agent can tell done from not-done.

## State the positive

- Write what to do. A prohibition drags the forbidden behavior into context and half-reads as a suggestion.
- Hard bounds (safety, data integrity, authorization) earn one crisp `Never` line paired with the positive redirect.
- Turn recurring failure modes into explicit checks for a fresh verification pass (`check-work`).

## Pruning and the tests

- **Decision test:** if a line does not change a decision the agent will make, delete it.
- **No-op test:** if removing a suspect line leaves task output unchanged, it was a no-op—delete the whole sentence.
- **Length follows semantic completeness, never arbitrary caps:** stop when every surviving line earns its place, and prune stale or duplicate lines on every update.
- **The live environment is truth:** configs, actual files, and directory layouts beat stale prose. Fix or delete outdated claims in place rather than appending contradictory paragraphs.

## One home per rule

- A rule lives once, in its single authoritative place. Every other file points to it by name rather than copying it.
- Duplication wastes context and drifts whenever one copy gets edited.
