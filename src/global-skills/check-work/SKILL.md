---
name: check-work
description: "Use after completing a draft, analysis, script, or figure to run a constructive fresh-eyes check against the current goal and real files."
---

# Check Work (Constructive Fresh-Eyes Review)

Catch goal mismatches, silent data or citation errors, and broken outputs before they reach the researcher—constructively, never through adversarial nitpicking.

## Goal & Standard
A fresh reviewer with no memory of how the work was produced judges the **actual artifact the researcher will open** against the researcher's current goal, checking objective invariants first and craft second.

## How to Run

1. **Dispatch cold and self-contained.**
   - Spawn a fresh subagent (no prior chat history; never edits project or source files, but may run verification commands). If subagents are unavailable in your current setup, switch to a separate fresh review pass reading files directly from disk.
   - Hand the checker only: (a) the researcher's **current** goal and constraints (reflecting any mid-task steers, not superseded instructions), (b) `AGENTS.md`, (c) the produced files/outputs, and (d) the paired sources (`sources/` or `data/`, `work/sources_ledger.md`, tables, scripts, figures, `reference/`). Do not pass your prior reasoning or excuses.

2. **Check objective invariants first, craft second.**
   - *Goal fit:* Does the deliverable answer what the researcher currently asked for, without unasked scope creep?
   - *Right instrument for the claim:* Inspect the real output—re-run scripts on real local data (check rows in vs. out, `NaN`s, units, fit outputs), open rendered pages/figures visually (check clipped labels, page gaps, axis units, and—for multi-figure or multi-slide sets—consistent styling against `reference/`), or verify quotes verbatim against opened source files/pages. Read long documents in ordered chunks rather than trusting a truncated read. Never pass a figure or layout from a text-only read.
   - *No silent drift:* Confirm numbers and units match across text, tables, and figures; hedges and limitations were neither weakened nor inflated; original files in `sources/` or `data/` are untouched; Zotero fields in `.docx` files were not touched.
   - *Readability & reuse:* Are prose, labels, variable names, and comments clear enough for the researcher to understand and adjust?

3. **Report constructively and act cleanly.**
   Return a short, structured report:
   - **Verdict:** `Ready` or `Needs quick fix`
   - **Must fix:** Concrete file/line/figure issue + plain-language fix direction (blockers only)
   - **Optional polish:** Non-blocking improvements
   - **Verified:** 2–4 bullets naming the exact files, runs, quotes, or rendered pages checked
   - **Limits:** Anything that could not be verified (e.g., paywalled PDF; if a `.docx` cannot be rendered visually in this environment, note it here and ask the researcher to check page layout in Word)

4. **Close the loop (capped).**
   - Fix clear mechanical blockers and re-check (at most **2 fix-and-recheck rounds**; if still failing, stop and report the exact blocker to the researcher).
   - Escalate scientific, editorial, or data-interpretation choices to the researcher instead of guessing.
