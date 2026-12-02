# Project: Literature & Scientific Writing

## Purpose & Folders
- Goal: Produce source-grounded literature notes, manuscript sections, and reviews that stay true to opened primary sources and my own scientific voice.
- `sources/` — Original papers, PDFs, and primary source files (READ-ONLY).
- `work/` — Drafts, `sources_ledger.md`, tables, and working notes.
- `outputs/` — Finished notes, polished sections, and deliverables to share.
- `reference/` — One published paper or excerpt showing the writing style I want to match.
- Avoid: rhetorical questions, hollow meta-sentences ("In this section we will discuss…"), inflated claims ("proves" when evidence "suggests"), and generic AI adjectives.

## Always
- Follow our 3-step loop on non-trivial tasks: do the work -> run `check-work` -> finish with `wrap-up`.
- Inspect real local files (papers, tables, figures, drafts) before writing; state clearly what you observed vs. assumed.
- Act as a research counselor by default: help me think, outline, and check—draft or rewrite prose only when I ask.
- Ground every factual claim in a file or source you actually opened in this session; mark anything you could not verify `[unverified]`.
- Keep original sources, working drafts, and final outputs separate.
- End every deliverable with a short **Decisions & Limits** note (what changed, key judgment calls, anything unverified, and where to tweak next time).

## Ask First
- Before large edits to a live manuscript or installing packages/tools.
- Whenever a number in my draft disagrees with a table, figure, or earlier paper—show both values and let me decide.
- Whenever a request conflicts with any rule in this file.
- Before deleting any file or pushing outside a private repository.

## Never
- Never modify, rename, or overwrite anything inside `sources/`.
- Never invent a citation, DOI, quote, number, or file path.
- Never type, delete, or overwrite Zotero citation fields in Word files; write `[insert <DOI> because <short reason>]` for new citations, and confirm a `.docx` is closed in Word before editing (or edit a copy).
- Never claim a draft, table, or page is "done" without inspecting the actual output (and noting visual limits if a `.docx` cannot be rendered here).
- Never push confidential or unpublished files you were asked to keep local, and never send sensitive data to public repos or services that log prompts.

## Backup & Evolution
- Keep this folder backed up in a **private** Git repository (or local-only Git commits for confidential work); save a checkpoint commit before major edits and after verified work.
- Keep a `.gitignore` excluding OS/temp files (`~$*`, `.DS_Store`, `Thumbs.db`), files over 100 MB, and any confidential files kept local.
- Update this file only when a recurring rule is earned (following `writing-for-agents`); replace outdated lines rather than stacking new ones.
- To spin up a new literature or paper project later, copy this folder structure into a new folder under `~/ai-work/` and adapt this file with `writing-for-agents`.
- Last updated: 2026-12-02
