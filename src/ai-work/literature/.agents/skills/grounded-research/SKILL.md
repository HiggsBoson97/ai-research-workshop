---
name: grounded-research
description: "Use when researching literature, summarizing papers, or synthesizing web and local sources into a cited, fact-checked answer or report."
---

# Grounded Research

Produce literature answers and research reports where every factual claim traces to an opened primary source, with zero invented citations or hidden gaps.

## Goal & Standard
A good result opens real local sources and primary web pages first, registers every source in a ledger *before* writing prose, copies verbatim quotes for key figures or claims, and separates verified evidence from `[unverified]` gaps.

## Workflow

1. **Orient and scope.** Clarify only if the question is genuinely ambiguous. Inspect local project files (`sources/`, local PDFs, notes) before searching the web.
   - Narrow lookup: answer directly (or at most 2 parallel search tracks).
   - Broad literature survey: decompose into 2–4 non-overlapping sub-questions.

2. **Gather primary evidence (parallel when broad).**
   - For broad topics, spawn fresh parallel subagents—one distinct angle, source scope, and time frame each, capping each track at ~10 search/fetch steps so none loops or burns quota. If subagents are unavailable, run the tracks sequentially yourself.
   - Read primary sources (actual papers, local source files, official docs); never cite a search snippet or secondary summary as if you read the underlying paper.
   - If a track stalls or hits its cap, return verified partial findings plus explicit gaps rather than looping.

3. **Register at retrieval time (before writing prose).**
   - Record every consulted source immediately in `work/sources_ledger.md` (create if missing; reuse within the same project so IDs stay stable) with columns: `ID | Author/Title & Year | DOI / URL / Local File | Verbatim Quote (exact wording from opened source)`.
   - Never reconstruct URLs, DOIs, or IDs from memory after drafting, and never renumber existing IDs mid-project.
   - Copy verbatim quotes directly from the opened document for every load-bearing figure, date, method, or disputed claim.
   - If you could only read an abstract or secondary summary (e.g., paywalled paper), tag the ledger row `[abstract-only]` or `[secondary]` and never cite a quantitative claim from it without stating that limit.

4. **Cite while drafting.**
   - Write prose using only IDs already in `work/sources_ledger.md`, placed right after each supported sentence with no space: `Ice is less dense than liquid water.[1][2]` (at most 3 IDs per sentence; never dump citations only at the end of a paragraph).
   - Mark any load-bearing claim you could not verify `[unverified]` instead of guessing. If most claims end up `[unverified]`, gather more sources or state that clearly up front.
   - When two sources conflict, report both with their own IDs and quotes rather than smoothing over the disagreement.
   - For text intended for a Word manuscript managed with Zotero, use the Zotero placeholder format defined in `AGENTS.md` instead of numbered superscripts.

5. **Synthesize clearly.**
   - Start with a 2–3 sentence top-line answer.
   - End with a `## Sources` block rendered directly from `work/sources_ledger.md`, listing only the IDs cited in this report (no uncited rows from the project ledger, never hand-retyped URLs), plus a brief `## Unresolved & Gaps` section listing conflicting sources, paywalled papers, or unanswered sub-questions.

## Done Check
Before handing back, run `check-work` against `work/sources_ledger.md` and the opened sources to confirm every `[n]` exists in the ledger, every verbatim quote matches the opened file/page, and no sentence claims more than its quote supports.
