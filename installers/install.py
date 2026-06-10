#!/usr/bin/env python3
"""Install this single skill for local agent apps (Claude Code / Codex / Cursor).

Generated mirror installer — copies skills/verify-refs to ~/.claude/skills and
~/.agents/skills. Stdlib-only.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL = "verify-refs"


def targets(which: str) -> list[Path]:
    home = Path.home()
    dests = {"claude": home / ".claude" / "skills", "codex": home / ".agents" / "skills"}
    return [dests[which]] if which in dests else list(dests.values())


def install(which: str) -> int:
    src = REPO_ROOT / "skills" / SKILL
    if not (src / "SKILL.md").is_file():
        print(f"ERROR: {src}/SKILL.md not found", file=sys.stderr)
        return 1
    for dest in targets(which):
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src, dest / SKILL, dirs_exist_ok=True)
        ok = (dest / SKILL / "SKILL.md").is_file()
        print(f"  {'installed' if ok else 'FAILED'} {SKILL} -> {dest}")
        if not ok:
            return 1
    print("Done. Restart your agent, then use /" + SKILL + ".")
    return 0


def self_test() -> int:
    src = REPO_ROOT / "skills" / SKILL
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "skills"
        dest.mkdir(parents=True)
        shutil.copytree(src, dest / SKILL, dirs_exist_ok=True)
        ok = (dest / SKILL / "SKILL.md").is_file()
    print(f"self-test: {'OK' if ok else 'FAIL'} ({SKILL} discoverable in temp target)")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Install the " + SKILL + " skill locally.")
    ap.add_argument("--target", choices=["all", "claude", "codex"], default="all")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    return self_test() if args.self_test else install(args.target)


if __name__ == "__main__":
    raise SystemExit(main())
