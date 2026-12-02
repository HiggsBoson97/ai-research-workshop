# Skill Documents (OpenCode)

A skill changes how the agent works on a recurring job—or it is a stack of no-ops.

## Frontmatter & Description
- Required YAML fields: `name` (lowercase words joined by hyphens, matching the folder name) and `description`.
- Quote `description` whenever it contains a colon so YAML parses cleanly.
- Write a clear, **trigger-first** description (under ~150 characters): start with `"Use when…"` and name the exact situations that should fire the skill.
- Keep `Not for:` exclusions in the body under `## When to Use`, not in the description.
- At startup OpenCode advertises only each skill's `name` and `description`; when a request matches, the agent calls its built-in `skill` tool (or the user triggers `/<name>`) to load `SKILL.md` and read relative files beside it.

## Structure Follows the Job
- **Goal-led (default):** goal, standard of a good result, key craft rules, and a done check.
- **Recipe:** ordered steps only where sequence is essential (e.g., register sources before prose).
- **Reference:** flat rules consulted on demand.
- Start single-file (`SKILL.md`). Split into `references/` (depth loaded on demand), `scripts/` (deterministic work), or `templates/` only when complexity genuinely earns it.
- Include a clear **Done Check** (or pointer to `check-work`) so defects are caught before handoff.

## Self-Containment & Rework
- A shipped skill stands alone: no notes about old drafts or where the idea came from; keep only live operational pointers (`AGENTS.md`, `references/...`, `scripts/...`).
- On every revision: verify claims against live folders/tools, merge duplicates, and delete dead lines. An edit that only adds text has failed.
- **Scope choice:** Put cross-project meta-workflows in `~/.agents/skills/<name>/` (auto-discovered by OpenCode and portable to Codex); put domain- or project-specific workflows in `<project>/.agents/skills/<name>/` so they stay compartmentalized and backed up with the project's Git repo.
