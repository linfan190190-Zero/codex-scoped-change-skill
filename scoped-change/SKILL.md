---
name: scoped-change
description: Use for branch-safe, minimal-scope code changes in websites, apps, APIs, UI, components, styles, tests, small backend fixes, or repository edits where Codex must avoid full rewrites, unrelated refactors, stale local overwrites, direct production deploys, force pushes, and server uploads. Also use when the user says sync/synchronize/push branch/PR, scoped change, safe branch, minimal diff, do not deploy, do not upload, do not overwrite, or the Chinese equivalents "同步分支", "支线修改", "最小范围修改", "不要部署", "不要上传服务器", "不要覆盖正式环境".
---

# Scoped Change

## Core Rule

Protect the user's working tree and production environment first.

Default to: inspect repo state -> create or use a task branch -> make the narrowest useful edit -> validate locally -> report a reviewable diff. Do not deploy, upload to servers, force push, or overwrite production as part of a normal code-change task.

## Start Every Task

1. Inspect repository state:

```bash
git status -sb
git branch --show-current
git diff --name-only
```

2. If the directory is not a Git repository, say branch protection is unavailable and continue only with strict file-scope control, local backups when replacing files, and validation.

3. If the current branch is `main`, `master`, `production`, `prod`, `stable`, or `release/*`, create a task branch before editing unless the user explicitly asks to stay on that branch.

Use `codex/<short-task-name>` by default.

4. If the worktree has unrelated user changes, do not overwrite or stage them. If your edit conflicts with them, stop and explain the conflict.

## Scope Control

Before editing, identify the smallest likely code path:

- route or page
- component
- style file
- utility or API handler
- related test
- config only when the request is explicitly about config

Use targeted search such as:

```bash
rg "<visible text | route | component | class | function>"
```

Open only relevant files and nearby context. Prefer small patches. Do not rewrite whole files, mass-format, sort imports across a project, upgrade dependencies, regenerate lockfiles, move directories, change CI/CD, change database migrations, or edit environment files unless the user explicitly asks.

## If Scope Must Expand

Stop before broadening the edit and report:

1. why the narrow path is not enough
2. which extra files or systems need to change
3. whether the reason is compatibility, architecture, dependency, stale-code risk, or production parity
4. what could break
5. the smallest expanded plan

Continue only after the user approves the broader scope.

## Remote And Production Safety

Treat normal code changes as non-deployment work.

Do not run `scp`, `rsync`, FTP/SFTP uploads, production deploy commands, `git push origin main`, `git push origin master`, `git push --force`, `git reset --hard`, or broad cleanup commands as part of a normal scoped change.

SSH is not categorically forbidden because many projects need read-only diagnostics. Use it only when the task requires remote inspection. Keep remote commands read-only unless the user explicitly requests a separate deployment, operations, or production-change task.

When the user says "sync" or "同步", interpret it as one of:

- push the current task branch
- create or update a PR
- provide a diff for review

Do not interpret sync as uploading files to a server or overwriting production.

## Validation

Run the smallest relevant checks:

```bash
git diff --check
git diff --stat
```

Then run targeted project checks when available, for example lint, build, focused tests, syntax checks, or a local browser preview for UI work. Do not run deploy commands.

If validation cannot run, state why and provide the best available static/manual checks.

## Optional Project Guardrails

For a project-local installation, use:

```bash
python scoped-change/scripts/install_project_guardrails.py --target /path/to/project
```

This writes a marked `AGENTS.md` block, a project-local `.agents/skills/scoped-change` copy, a conservative `.codex/rules/no-production-overwrite.rules` template, and a daily prompt template. Read the files in `references/` before changing those templates.

## Final Response

After a scoped change, respond with:

```text
Current branch:
Scope:
Changed files:
Why only these files changed:
Deliberately untouched files/areas:
Validation:
Remaining risk:
Next step:
```

Never claim production was updated unless the user made a separate explicit production deployment request and that deployment was actually performed and verified.
