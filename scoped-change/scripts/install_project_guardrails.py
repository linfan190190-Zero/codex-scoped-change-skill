#!/usr/bin/env python3
"""Install project-local scoped-change guardrails.

This script is intentionally generic. It writes only Codex configuration files
under the target project and never edits application source code.
"""

from __future__ import annotations

import argparse
import datetime as dt
import shutil
import subprocess
from pathlib import Path

START = "<!-- SCOPED_CHANGE_WORKFLOW_START -->"
END = "<!-- SCOPED_CHANGE_WORKFLOW_END -->"


def repo_root(path: Path) -> Path:
    try:
        output = subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return Path(output)
    except Exception:
        return path.resolve()


def stamp() -> str:
    return dt.datetime.now().strftime("%Y%m%d-%H%M%S")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, content: str, dry_run: bool) -> None:
    normalized = content.rstrip() + "\n"
    if path.exists() and read_text(path) == normalized:
        print(f"unchanged {path}")
        return
    if dry_run:
        print(f"would write {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = path.with_suffix(path.suffix + f".bak-{stamp()}")
        shutil.copy2(path, backup)
        print(f"backup {backup}")
    path.write_text(normalized, encoding="utf-8")
    print(f"wrote {path}")


def upsert_agents_block(path: Path, block_body: str, dry_run: bool) -> None:
    block = f"{START}\n\n{block_body.strip()}\n\n{END}"
    if path.exists():
        old = read_text(path)
    else:
        old = "# AGENTS.md\n\n"
    if START in old and END in old:
        before, rest = old.split(START, 1)
        _, after = rest.split(END, 1)
        new = before.rstrip() + "\n\n" + block + "\n" + after.lstrip()
    else:
        new = old.rstrip() + "\n\n" + block + "\n"
    write_text(path, new, dry_run)


def copy_skill(skill_root: Path, target_root: Path, dry_run: bool) -> None:
    dest = target_root / ".agents" / "skills" / "scoped-change"
    if dry_run:
        print(f"would copy {skill_root} -> {dest}")
        return
    if dest.exists():
        backup = dest.with_name(dest.name + f".bak-{stamp()}")
        shutil.move(str(dest), str(backup))
        print(f"backup {backup}")
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", ".git")
    shutil.copytree(skill_root, dest, ignore=ignore)
    print(f"copied {dest}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install scoped-change project guardrails.")
    parser.add_argument("--target", default=".", help="Project directory to install into.")
    parser.add_argument("--dry-run", action="store_true", help="Show writes without changing files.")
    args = parser.parse_args()

    skill_root = Path(__file__).resolve().parents[1]
    references = skill_root / "references"
    target_root = repo_root(Path(args.target))

    agents_block = read_text(references / "agents-block.md")
    rules = read_text(references / "no-production-overwrite.rules")
    daily_prompt = read_text(references / "daily-prompt.md")

    upsert_agents_block(target_root / "AGENTS.md", agents_block, args.dry_run)
    copy_skill(skill_root, target_root, args.dry_run)
    write_text(target_root / ".codex" / "rules" / "no-production-overwrite.rules", rules, args.dry_run)
    write_text(target_root / ".codex" / "SCOPED_CHANGE_PROMPT.md", daily_prompt, args.dry_run)

    print("")
    print("Scoped-change guardrail installation complete." if not args.dry_run else "Dry run complete.")
    print("Restart Codex or reopen the project if your environment requires it to reload AGENTS, skills, or rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

