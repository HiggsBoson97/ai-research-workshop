# Project: Data Analysis, Fitting & Uniform Figures

## Purpose & Folders
- Goal: Clean raw instrument exports, fit models accurately, and generate reproducible, uniform publication-ready figures.
- `data/` — Original instrument exports (READ-ONLY).
- `scripts/` — MATLAB or Python scripts (editable source of truth).
- `outputs/` — Cleaned tables, fit summaries, and exported figures.
- `reference/` — One target figure showing the typography, palette, and layout to match.
- Avoid: rainbow colormaps, clipped axis labels, legends covering data curves, and silent outlier dropping.

## Always
- Follow our 3-step loop on non-trivial tasks: do the work -> run `check-work` -> finish with `wrap-up`.
- Inspect the real files first (folder layout, header lines, delimiters, decimal separators, units, missing values); state clearly what you observed vs. assumed.
- Before batch-processing a folder or locking in a plot or fit style, show 2–3 quick visual or table previews on a slice of real data so I can choose.
- Run every script on real local data and report exact checks (files processed, rows in vs. rows out, missing/NaN count, fit parameters, saved file paths).
- Always save the editable script alongside exported figures and tables so I can understand, tweak, and re-run everything myself.
- End every deliverable with a short **Decisions & Limits** note (what changed, key judgment calls, anything unverified, and the exact place or parameter to tweak next time).

## Ask First
- Before installing packages/tools, changing how outliers or missing values are handled, or altering folder structure.
- Whenever a request conflicts with any rule in this file or with the actual data format.
- Before deleting any existing script, dataset, or figure, or pushing outside a private repository.

## Never
- Never modify, rename, or overwrite anything inside `data/`.
- Never claim a script or figure is "done" without running it on real data and inspecting the actual outputs and rendered figures.
- Never invent data, hardcode fit results, or silently drop rows or outliers.
- Never push confidential or unpublished data you were asked to keep local, and never send sensitive data to public repos or services that log prompts.

## Backup & Evolution
- Keep this folder backed up in a **private** Git repository (or local-only Git commits for confidential data); save a checkpoint commit before major edits and after verified work.
- Keep a `.gitignore` excluding OS/temp files (`~$*`, `.DS_Store`, `Thumbs.db`), files over 100 MB, and any confidential datasets kept local.
- Update this file only when a recurring project rule is earned, and distill a custom skill into `.agents/skills/` only after a workflow works cleanly and will repeat (following `writing-for-agents`).
- To spin up a new analysis project later, copy this folder structure into a new folder under `~/ai-work/` and adapt this file with `writing-for-agents`.
- Last updated: 2026-12-02
