# AGENTS.md Files (OpenCode)

An `AGENTS.md` is a project's standing context checkpoint: it gives OpenCode what it needs to work safely and accurately in that folder from turn one.

## How OpenCode Discovers & Inherits `AGENTS.md`
1. **Global scope:** `~/.config/opencode/AGENTS.md` loads in every session if present.
2. **Upward walk (critical rule!):** OpenCode walks **upward** from the current workspace directory all the way toward your home directory (`~`), **combining every `AGENTS.md` it finds along the path** (it does not override or resolve conflicts automatically).
3. **Isolation vs. Inheritance:**
   - **Separate projects** (e.g., `~/ai-work/literature/` and `~/ai-work/coding/`): leave **no** `AGENTS.md` in `~/ai-work/` (or in `~`) so `literature/` and `coding/` stay strictly isolated!
   - **Subfolders of one project** (e.g., `my-thesis/AGENTS.md` + `my-thesis/chapter-3/AGENTS.md`): intentional inheritance—both combine automatically.
   - Note: OpenCode also discovers nested `AGENTS.md` files below the workspace as it reads files in child directories.

## What a Good Project `AGENTS.md` Contains
Keep it clear, plain-language, and structured around real decisions:
1. **Purpose & Folders:** 1-sentence goal, first-layer subfolders (marking read-only source/data folders), style reference folder (`reference/`), and 2–3 concrete `Avoid:` anti-patterns.
2. **Operational Rule Buckets** (keep them distinct—do not blur them into prose):
   - **Always:** habits to run without asking (verification, previews, 3-step loop, `Decisions & Limits`).
   - **Ask First:** decisions that belong to the researcher (large edits, conflicting numbers, outlier handling, package installs, deletes).
   - **Never:** hard bounds paired with a positive redirect (read-only originals, no invented citations/data, Zotero safety, privacy).
3. **Backup & Evolution:** private Git / `.gitignore` expectations, how to update this file cleanly, and a `Last updated: YYYY-MM-DD` line.

## Line Discipline & Compaction
- Length follows **semantic completeness and clarity**, never an arbitrary line cap—but every line loads on every turn, so every line must pass the decision test (`references/levers.md`).
- Put the highest-priority behavioral rules near the top.
- Verify operational claims (folder names, commands, paths) against the real directory before keeping them.
- **Compact on every update:** replace stale lines or merge duplicates instead of appending new paragraphs.
