#!/usr/bin/env python3
"""Build dist/day1-codex.zip and dist/day1-opencode.zip from src/ and validate."""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"


def add_tree(zf: zipfile.ZipFile, src_dir: Path, arc_prefix: str) -> None:
    for path in sorted(src_dir.rglob("*")):
        if path.is_dir() or path.name == ".DS_Store":
            continue
        rel = path.relative_to(src_dir).as_posix()
        zf.write(path, f"{arc_prefix}/{rel}")


def validate_skill(skill_md: Path) -> list[str]:
    errors: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return [f"{skill_md}: missing YAML frontmatter"]
    fm = m.group(1)
    name_m = re.search(r'^name:\s*"?([^"\n]+)"?\s*$', fm, re.M)
    desc_m = re.search(r'^description:\s*"([^"\n]+)"\s*$', fm, re.M)
    if not name_m:
        errors.append(f"{skill_md}: missing name field")
    if not desc_m:
        errors.append(f"{skill_md}: missing quoted description field")
    else:
        desc = desc_m.group(1)
        if len(desc) > 150:
            errors.append(f"{skill_md}: description length {len(desc)} > 150")
    for forbidden in ("openbot-skill-creator", "read_local_skill", "$HERMES_HOME", "raw/"):
        if forbidden in text:
            errors.append(f"{skill_md}: contains forbidden string {forbidden!r}")
    return errors


def build_zip(harness: str) -> Path:
    DIST.mkdir(parents=True, exist_ok=True)
    out_zip = DIST / f"day1-{harness}.zip"
    root_folder = f"day1-{harness}"
    setup_file = SRC / "harness-guides" / f"SETUP-{harness.upper()}.md"
    wfa_dir = SRC / "global-skills" / f"writing-for-agents-{harness}"
    wfa_shared = SRC / "global-skills" / "writing-for-agents-shared"

    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(setup_file, f"{root_folder}/{setup_file.name}")
        add_tree(zf, SRC / "global-skills" / "check-work", f"{root_folder}/global-skills/check-work")
        add_tree(zf, SRC / "global-skills" / "wrap-up", f"{root_folder}/global-skills/wrap-up")
        add_tree(zf, wfa_dir, f"{root_folder}/global-skills/writing-for-agents")
        add_tree(zf, wfa_shared, f"{root_folder}/global-skills/writing-for-agents")
        add_tree(zf, SRC / "ai-work", f"{root_folder}/ai-work")

    return out_zip


def verify_zip(zip_path: Path, harness: str) -> list[str]:
    errors: list[str] = []
    other = "opencode" if harness == "codex" else "codex"
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = set(zf.namelist())
        prefix = f"day1-{harness}"
        required = [
            f"{prefix}/SETUP-{harness.upper()}.md",
            f"{prefix}/global-skills/check-work/SKILL.md",
            f"{prefix}/global-skills/wrap-up/SKILL.md",
            f"{prefix}/global-skills/writing-for-agents/SKILL.md",
            f"{prefix}/global-skills/writing-for-agents/references/levers.md",
            f"{prefix}/global-skills/writing-for-agents/references/skill-documents.md",
            f"{prefix}/global-skills/writing-for-agents/references/agents-md.md",
            f"{prefix}/global-skills/writing-for-agents/references/how-to-dispatch-subagents.md",
            f"{prefix}/ai-work/literature/AGENTS.md",
            f"{prefix}/ai-work/literature/.gitignore",
            f"{prefix}/ai-work/literature/.agents/skills/grounded-research/SKILL.md",
            f"{prefix}/ai-work/literature/.agents/skills/scientific-writing/SKILL.md",
            f"{prefix}/ai-work/coding/AGENTS.md",
            f"{prefix}/ai-work/coding/.gitignore",
        ]
        for req in required:
            if req not in names:
                errors.append(f"{zip_path.name}: missing {req}")
        if f"{prefix}/ai-work/AGENTS.md" in names:
            errors.append(f"{zip_path.name}: forbidden root ai-work/AGENTS.md present")
        if any(n.startswith(f"{prefix}/ai-work/coding/.agents/") for n in names):
            errors.append(f"{zip_path.name}: coding/ must not contain pre-made skills")
        if f"{prefix}/SETUP-{other.upper()}.md" in names:
            errors.append(f"{zip_path.name}: contains wrong harness setup guide")
    return errors


def main() -> int:
    errors: list[str] = []
    for skill_md in sorted(SRC.rglob("SKILL.md")):
        errors.extend(validate_skill(skill_md))

    for harness in ("codex", "opencode"):
        z = build_zip(harness)
        errors.extend(verify_zip(z, harness))
        with zipfile.ZipFile(z) as zf:
            print(f"Built {z.relative_to(ROOT)} ({len(zf.namelist())} files, {z.stat().st_size} bytes)")

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1

    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
