# Day 1 Workshop Setup Guide — OpenCode Desktop

> **For the agent:** You are guiding a beginner researcher through a friendly, one-time Day-1 setup in **OpenCode Desktop** on their personal Windows or macOS computer. Speak plainly (in the user's language, usually Italian), explain each step in 1–2 sentences before asking them to click or approve anything, and **never** ask the user to paste passwords or GitHub tokens into chat.

## Goal & Done Bar
When setup is complete:
1. The user has a working free model selected in OpenCode Desktop (recommended for Day 1: **DeepSeek v4.1 Flash Free**) and knows the free-model privacy rule (*public/practice data only; never paste unpublished or confidential data into free cloud models whose provider may log prompts*).
2. `git` and `gh` are installed, configured with the user's personal GitHub account, and authenticated (`gh auth status` succeeds).
3. The 3 **global skills** (`check-work`, `wrap-up`, `writing-for-agents`) are installed in `~/.agents/skills/` (`%USERPROFILE%\.agents\skills\` on Windows — natively auto-discovered by OpenCode and 100% portable if the user ever switches to Codex!).
4. The user's home folder contains `ai-work/` (`C:\Users\<user>\ai-work\` on Windows, `~/ai-work/` on macOS) with **no `AGENTS.md` in `ai-work/` itself** (critical in OpenCode!), and two isolated project folders inside it:
   - `ai-work/literature/` (with `AGENTS.md`, `.gitignore`, `.agents/skills/{grounded-research,scientific-writing}`, `sources/`, `reference/`, `work/`, `outputs/`, `EXERCISE.md`) — initialized as a **private** GitHub repository and pushed.
   - `ai-work/coding/` (with `AGENTS.md`, `.gitignore`, `data/`, `reference/`, `scripts/`, `outputs/`, and **no** project skills yet — ready for Day 2).

---

## Step 1 — Install & Connect `git` and `gh` (Personal GitHub Account)

Check whether `git` and `gh` are already installed (`git --version`, `gh --version`).

### If missing on Windows
1. Check `winget --version`. If available, install with:
   ```powershell
   winget install --id Git.Git -e --accept-package-agreements --accept-source-agreements
   winget install --id GitHub.cli -e --accept-package-agreements --accept-source-agreements
   ```
   - **Criticality — UAC popup:** Warn the user before running that Windows will show a permission popup ("Vuoi consentire a questa app di apportare modifiche al dispositivo?") that they must approve.
   - **Criticality — `PATH` refresh:** Right after `winget` finishes, reload `PATH` in the current PowerShell session:
     ```powershell
     $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
     ```
     If `git` or `gh` still says "not found", invoke the full paths directly (`C:\Program Files\Git\cmd\git.exe`, `C:\Program Files\GitHub CLI\gh.exe`).
   - **Fallback if `winget` is missing:** Give the user the official download links (`https://git-scm.com/download/win` and `https://cli.github.com/`) and wait until they finish clicking Next.

### If missing on macOS
1. Check `xcode-select -p`. If missing, run `xcode-select --install` and warn the user to accept the macOS Command Line Tools popup (takes a few minutes).
2. For `gh`: check `which brew`. If Homebrew is already installed, run `brew install gh`. **Do not install Homebrew mid-workshop** (too slow); if `brew` is absent, guide the user to download the official macOS installer from `https://cli.github.com/`.

### Authenticate `gh` & Configure `git`
1. Ask the user if they already have their free personal GitHub account. If not, guide them to `https://github.com/signup` in their browser first.
2. **Criticality — Non-TTY shell hang:** **Never** run bare interactive `gh auth login` (it waits for arrow-key prompts and hangs in desktop agent shells). Always run:
   ```bash
   gh auth login --hostname github.com --git-protocol https --web
   ```
   - Read the 8-character one-time code (`XXXX-XXXX`) printed by `gh`, show it clearly to the user, and have them enter it at `https://github.com/login/device` in their browser.
   - **1-line fallback:** If the desktop shell drops TTY output and does not print the code, ask the user to open PowerShell (Windows) or Terminal (macOS) once and run:
     ```bash
     gh auth login -p https -w
     ```
     Then re-check `gh auth status` here. **Never** ask for a PAT/token in chat.
3. Wire Git credentials and identity:
   ```bash
   gh auth setup-git
   git config --global init.defaultBranch main
   ```
   Check `git config --global user.name` and `user.email`. If unset, ask the user for their display name and email (offer their GitHub noreply email from `gh api user --jq '.id as $id | .login as $l | "\($id)+\($l)@users.noreply.github.com"'` if they prefer privacy) and set both.

---

## Step 2 — Install Global Skills (`~/.agents/skills/`)

Copy the 3 folders inside this zip's `global-skills/` directory into:
- **macOS:** `~/.agents/skills/`
- **Windows:** `%USERPROFILE%\.agents\skills\`

*(OpenCode natively discovers `~/.agents/skills/` and `.agents/skills/` right alongside `~/.config/opencode/skills/` and `.opencode/skills/`, so using `.agents/skills/` keeps everything compatible across OpenCode and Codex.)*

Verify all 3 exist:
- `check-work/SKILL.md`
- `wrap-up/SKILL.md`
- `writing-for-agents/SKILL.md` (OpenCode edition, with `references/`)

Explain briefly to the user: *these 3 skills are now **global**—OpenCode will discover them in every project you open via its built-in `skill` tool (or `/check-work`, `/wrap-up`, `/writing-for-agents`).*

---

## Step 3 — Create `~/ai-work/` (`literature/` & `coding/`) + Private Backup Repo

1. Create `ai-work/` directly inside the user's home folder (`%USERPROFILE%\ai-work` on Windows, `~/ai-work` on macOS).
   - **Criticality — Why NOT `Documenti` / `Documents`?** On Windows and macOS, `Documents`/`Documenti` is often synced by OneDrive or iCloud, which corrupts `.git/` folders (`index.lock` errors) and mixes localized folder names. Placing `ai-work/` directly in the user's home folder avoids this completely.
2. Copy this zip's `ai-work/literature/` and `ai-work/coding/` into the user's `ai-work/` folder (do not overwrite existing user files without asking).
   - **Criticality — OpenCode upward `AGENTS.md` walk:** OpenCode walks upward from your opened folder toward `~` and combines every `AGENTS.md` it finds. Make sure there is **no** `AGENTS.md` inside `ai-work/` (or in `~`) so `literature/` and `coding/` stay strictly isolated!
3. Initialize `ai-work/literature/` as a **private** GitHub backup repository:
   - Verify `.gitignore` is already in place before `git add`.
   - Ask the user to confirm the repository name (default: `ai-work-literature`) and confirm it will be **private**.
   - Run inside `ai-work/literature/`:
     ```bash
     git init
     git add .
     git commit -m "Initial Day-1 literature workshop setup"
     gh repo create ai-work-literature --private --source=. --push
     ```
   - Verify privacy explicitly: run `gh repo view --json isPrivate` and confirm `"isPrivate": true` to the user.

---

## Step 4 — Hand Off to Day-1 Exercise

Tell the user setup is verified and complete, and ask them to **open the folder `ai-work/literature` as their workspace in OpenCode Desktop** (so OpenCode loads `literature/AGENTS.md` and the 2 project-local skills `grounded-research` and `scientific-writing`). Once open, they can follow `EXERCISE.md` inside `literature/`.

### Quick OS & OpenCode Reminders
- **Free model & privacy:** For this workshop use **DeepSeek v4.1 Flash Free** (all Day-1 practice files in `sources/` are 100% synthetic/public). For real unpublished or confidential lab data, never use free cloud tiers whose provider logs prompts.
- **OpenCode permission prompts:** OpenCode asks before running shell commands or loading certain actions—review each prompt and click Allow.
- **Word `.docx` locks on Windows:** Always close a `.docx` file in Microsoft Word before asking OpenCode to edit it.
- **No Python needed on Day 1:** `grounded-research` uses a plain Markdown ledger (`work/sources_ledger.md`), avoiding Windows' Microsoft Store `python.exe` stub.
