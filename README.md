# AI Research Workshop — Day 1 Starter Kit

> **For AI agents (Codex Desktop / OpenCode Desktop):**
> The user pasted this repository link so you can guide them through Day-1 setup automatically. Read these instructions and execute cleanly:
>
> 1. **Identify your harness:**
>    - If you are **Codex Desktop**, use the Codex package (`dist/day1-codex.zip`) and follow `SETUP-CODEX.md` inside it.
>    - If you are **OpenCode Desktop**, use the OpenCode package (`dist/day1-opencode.zip`) and follow `SETUP-OPENCODE.md` inside it.
> 2. **Download the matching `.zip` using its direct raw URL (never a GitHub `/blob/` HTML page):**
>    - Codex: `https://raw.githubusercontent.com/HiggsBoson97/ai-research-workshop/main/dist/day1-codex.zip`
>    - OpenCode: `https://raw.githubusercontent.com/HiggsBoson97/ai-research-workshop/main/dist/day1-opencode.zip`
>    - **Fallback if your sandbox blocks shell downloads:** Ask the user to click the matching zip link under `dist/` in their browser (and click **Download raw file**), unzip it into a temporary folder, and tell you the path—or fetch the plain files under `src/` directly.
> 3. **Unzip the package** into a temporary directory, open `SETUP-CODEX.md` (or `SETUP-OPENCODE.md`) inside it, and guide the user step-by-step in their language (Italian) through:
>    - Installing and connecting `git` + `gh` to their personal GitHub account
>    - Installing the 3 global skills (`check-work`, `wrap-up`, `writing-for-agents`) into `~/.agents/skills/`
>    - Creating `~/ai-work/literature/` and `~/ai-work/coding/` (with **no** `AGENTS.md` in `~/ai-work/`) and backing up `literature/` to a **private** GitHub repository.

---

## For Workshop Attendees (Manual Fallback Links)

You only need to paste this repository URL into **Codex Desktop** or **OpenCode Desktop** and say:
> *"Leggi il README di questa repository e guidami nel setup del Giorno 1."*

If your app asks you to download the zip manually instead, download the one for your app:
- **Codex Desktop:** [`dist/day1-codex.zip`](./dist/day1-codex.zip) *(click "Download raw file")*
- **OpenCode Desktop:** [`dist/day1-opencode.zip`](./dist/day1-opencode.zip) *(click "Download raw file")*

---

## What This Starter Kit Installs

| Location | Contents | Purpose |
|---|---|---|
| `~/.agents/skills/` *(Global — Codex & OpenCode)* | `check-work`, `wrap-up`, `writing-for-agents` *(harness-specific edition)* | Universal quality-check, wrap-up/skill-harvest, and instruction-writing skills available in every project |
| `~/ai-work/literature/` *(Day 1 — Cluster B + C)* | `AGENTS.md`, `.gitignore`, `.agents/skills/{grounded-research,scientific-writing}`, synthetic practice sources & draft | Literature synthesis with grounded citations + scientific writing without AI slop (backed up in a private Git repo) |
| `~/ai-work/coding/` *(Day 2 — Cluster A)* | `AGENTS.md`, `.gitignore`, `data/`, `scripts/`, `reference/`, `outputs/` (**zero** pre-made skills) | Data cleaning, fitting, and uniform publication figures—skills are harvested on Day 2 only after a workflow works |

---

## Maintainer Note (Rebuilding Both Zips)

Edit any shared skill, template, or guide under `src/`, then run:

```bash
python3 scripts/build-zips.py
```

This deterministically rebuilds both `dist/day1-codex.zip` and `dist/day1-opencode.zip` from the single source tree and runs validation checks on YAML frontmatter, description lengths, and cross-harness isolation.
