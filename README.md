# Codex Scoped Change Skill

`scoped-change` is a generic Codex Skill for branch-safe, minimal-scope code changes.

It helps Codex avoid common production accidents:

- full project overwrites
- stale local files replacing production files
- unrelated refactors during small fixes
- direct production deploys during ordinary edits
- force pushes and destructive git cleanup
- treating "sync" as server upload

The Skill is intentionally generic. It contains no private project names, domains, server addresses, account identifiers, credentials, or business-specific assumptions.

## Install As A Global Skill

Copy the `scoped-change` folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R scoped-change ~/.codex/skills/scoped-change
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse -Force .\scoped-change "$env:USERPROFILE\.codex\skills\scoped-change"
```

Restart Codex or reopen the project if your environment requires a reload.

## Install Project Guardrails

From the repository root, run:

```bash
python scoped-change/scripts/install_project_guardrails.py --target .
```

Preview first:

```bash
python scoped-change/scripts/install_project_guardrails.py --target . --dry-run
```

The installer writes only Codex-facing files:

- `AGENTS.md` marked workflow block
- `.agents/skills/scoped-change/`
- `.codex/rules/no-production-overwrite.rules`
- `.codex/SCOPED_CHANGE_PROMPT.md`

Existing replaced files or directories are backed up with a timestamp.

## Daily Use

```text
$scoped-change Fix the mobile navigation spacing. Use a task branch, change only related files, do not deploy, do not upload to a server, and report the diff.
```

When you say "sync", Codex should treat it as pushing the task branch or creating/updating a PR, not uploading files to production.

## Notes

The rules template is conservative and may depend on your Codex rules runtime. Treat rules as a last line of defense. The Skill and AGENTS instructions are the primary workflow contract.

