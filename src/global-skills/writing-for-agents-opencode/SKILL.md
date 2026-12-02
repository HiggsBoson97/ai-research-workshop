---
name: writing-for-agents
description: "Use when writing, reworking, or trimming OpenCode agent instructions: skills (SKILL.md) and AGENTS.md files."
---

# Writing for Agents (OpenCode Edition)

Guide for creating, reworking, and trimming `SKILL.md` skills and `AGENTS.md` project instructions in **OpenCode Desktop / CLI**.

## When to Use
- Creating a new skill after a workflow works cleanly and will repeat
- Updating, simplifying, or trimming an existing skill or `AGENTS.md`
- Setting up a new project folder under `~/ai-work/` based on an existing template

Not for: running an existing skill during normal project work.

## Reference Map
Read the files you need for the current edit:
- Always start with `references/levers.md` (universal authoring tests and pruning rules).
- Writing or revising a skill -> also read `references/skill-documents.md`.
- Writing or revising `AGENTS.md` -> also read `references/agents-md.md`.
- Skill delegates to subagents -> also read `references/how-to-dispatch-subagents.md`.

## Goal Over Procedure
Direct the agent toward **what to achieve** and **how a good result is recognized**; do not script every click or step unless order itself is the point (such as logging sources before drafting, or a build sequence). A capable model figures out the method—over-scripting lowers output quality.

Distill skills lazily from real runs that already worked. Never invent speculative skills before solving the real task once.

## One Home Each
Every rule belongs in exactly one layer:

| Layer | Holds | Loaded |
|---|---|---|
| Global `AGENTS.md` (`~/.config/opencode/AGENTS.md`) | Cross-project defaults that apply everywhere | Always |
| Project `AGENTS.md` | This project's goal, folders, standing guardrails (`Always / Ask First / Never`), and backup rules | Always in this project |
| Global Skill (`~/.agents/skills/<name>/SKILL.md` or `~/.config/opencode/skills/<name>/SKILL.md`) | Reusable meta-workflow needed across all projects (e.g., `check-work`, `wrap-up`, `writing-for-agents`) | On demand via `skill` tool |
| Project Skill (`.agents/skills/<name>/SKILL.md` or `.opencode/skills/<name>/SKILL.md`) | Reusable domain workflow specific to this project (e.g., `grounded-research`, `scientific-writing`) | On demand via `skill` tool |
| Scripts / Templates | Deterministic math, parsing, or formatting the agent should not re-derive | When run |

Placement rules:
- **Safety and authority always loaded:** Rules about read-only folders, privacy, backups, or asking before destructive edits live in `AGENTS.md`, never only inside a skill.
- **Cold self-containment:** Every skill and subagent prompt must work without prior chat history.
- **No duplication:** Put each rule in one file and point to it from everywhere else.

## OpenCode Discovery & Verification
- **Skills:** OpenCode natively auto-discovers `~/.agents/skills/<name>/SKILL.md` (global) and `.agents/skills/<name>/SKILL.md` (project) right alongside `~/.config/opencode/skills/` and `.opencode/skills/`. Standardizing on `.agents/skills/` and `~/.agents/skills/` keeps your skills portable across OpenCode and Codex with zero changes. OpenCode loads skills on demand through its built-in `skill` tool (or `/<name>`).
- **Verification:** After creating or revising a skill or `AGENTS.md`, check that frontmatter parses cleanly, every referenced file path exists, and exercise the file once on a real task (or a cold check) before considering it ready.
