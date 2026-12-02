---
name: wrap-up
description: "Use after work passes check-work to summarize choices, update AGENTS.md if earned, harvest a repeating workflow into a skill, and save a Git backup."
---

# Wrap Up (Learn, Maintain & Harvest)

Hand full understanding and control back to the researcher, keep project rules lean and accurate, distill genuinely repeating workflows into skills, and save a clean backup.

## Goal & Standard
Every finished task leaves the researcher sharper (not dependent on a black box) and leaves the project folder cleaner, backed up, and easier to run next time—without bloating `AGENTS.md` or creating premature skills.

## Steps

1. **Hand back control.**
   Deliver the short **Decisions & Limits** note defined in `AGENTS.md`, naming where outputs live and the exact place or parameter the researcher can adjust next time.

2. **Maintain `AGENTS.md` (only if earned).**
   - If a recurring project-specific rule or quirk surfaced (e.g., instrument CSV delimiter, spelling convention, folder quirk), load `writing-for-agents` and propose 1–2 crisp lines for `AGENTS.md`.
   - Replace or tighten stale lines rather than stacking new paragraphs. Skip if nothing recurring emerged.

3. **Check whether to harvest a skill (the 3-Question Rule).**
   Only propose creating or updating a skill when **all three** hold:
   1. *Proven:* The workflow already worked cleanly on real data or real drafts.
   2. *Repeating:* The researcher will run this same pattern on 3+ future datasets, figures, or papers (one-off analyses stay as scripts or notes, not skills).
   3. *Right home:* Project quirk -> `AGENTS.md`; exact math or formatting -> reusable script/template; repeating workflow & quality standard -> a skill in `.agents/skills/` (this project) or `~/.agents/skills/` (all projects).
   - If yes, load `writing-for-agents` and draft a concise, goal-first skill capturing the standard of a good result and the real pitfalls encountered—never a hardcoded copy of one dataset's script.

4. **Save a progressive backup.**
   - If this folder is a Git repository, check `git status` for accidental large (>100 MB), temporary, or confidential files, show the changed files and a 1-line commit message, and ask before committing and pushing to the private remote (unless already approved).
