---
name: scientific-writing
description: "Use when outlining, reviewing, or polishing a scientific manuscript section, abstract, or caption while preserving scientific claims and voice."
---

# Scientific Writing

Improve the clarity, structure, and flow of scientific manuscripts without inflating claims, altering numbers, breaking citations, or replacing the researcher's own voice with generic AI prose.

## Goal & Standard
A good result matches the researcher's own published style (not generic chatbot tone), obeys the **revision law** (*style may improve; claim strength must never increase unless the evidence increases*), and keeps the researcher in full authorship control.

## Rules & Craft

1. **Match the mode to the ask.**
   - *Counselor mode (default):* Give structural critique, flag weak logic or missing links, and point to exact sentences to improve—without ghostwriting the section.
   - *Polish or draft mode (only when asked):* Edit directly, keeping every change traceable to the researcher's goal.

2. **Anchor style in real examples, not adjectives.**
   - Name the section type first (Abstract, Introduction, Methods, Results, Discussion, Figure Caption, or Reviewer Response), since each has a different job.
   - Match the example in `reference/` (or ask for one) and honor the `Avoid:` anti-patterns in `AGENTS.md` rather than guessing what "clean" or "professional" means.
   - When the researcher changes direction mid-draft, update the section goal or outline in place so old and new instructions never contradict each other.

3. **Separate science verification from prose polish.**
   - First pass — *Accuracy & grounding:* Check numbers, units, figure/table consistency, hedges (`suggests` vs. `demonstrates`), and limitations against source files, following `AGENTS.md` whenever values disagree.
   - Second pass — *Prose polish:* Tighten sentences and cut generic AI habits (rhetorical questions, hollow throat-clearing like *"In this section we will discuss…"*, inflated adjectives) without touching numbers, units, hedges, or citations—and never invent new facts to smooth transitions.

4. **Apply the deletion test.**
   - Flag or cut any paragraph whose removal loses no new claim, logical link, or limitation (pure recap/bookkeeping paragraphs).

5. **Follow `AGENTS.md` file safety.**
   - Preserve existing Zotero fields and follow the Zotero placeholder format, `.docx` file-lock check, and Git checkpoint rules in `AGENTS.md`.

## Done Check
Before handing back, run `check-work` comparing original and revised text specifically for **scientific drift** (inflated hedges, dropped limitations, altered numbers/units, invented transition facts, broken citations) and inspect rendered pages when layout or figures are involved.
