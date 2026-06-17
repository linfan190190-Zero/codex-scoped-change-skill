### Scoped Change Safety Workflow

Codex should use a safe branch plus minimal-scope workflow for ordinary code changes.

- Do not overwrite a full project.
- Do not overwrite production with stale local files.
- Do not deploy production during ordinary code edits.
- Do not upload whole directories, build artifacts, or repositories to servers.
- Prefer a task branch such as `codex/fix-mobile-nav`.
- Modify only files directly related to the user's request.
- Do not perform opportunistic refactors, whole-project formatting, dependency upgrades, lockfile regeneration, CI/CD changes, deployment config changes, environment-file edits, or database migrations unless explicitly requested.
- If a narrow change is not enough, stop and explain the smallest expanded scope before editing more files.

Before editing, inspect:

```bash
git status -sb
git branch --show-current
git diff --name-only
```

If the current branch is `main`, `master`, `production`, `prod`, `stable`, or `release/*`, create a task branch before editing unless the user explicitly asks to stay.

If the worktree contains unrelated user changes, do not overwrite, revert, or stage them.

For ordinary code-change tasks, do not run:

```bash
scp
rsync
ftp
sftp
npm run deploy
pnpm deploy
yarn deploy
bun run deploy
vercel deploy --prod
netlify deploy --prod
firebase deploy
wrangler deploy
git push origin main
git push origin master
git push --force
git reset --hard
git clean -fd
```

SSH is allowed only for task-relevant diagnostics by default. Remote writes, uploads, service restarts, and production deployment require an explicit separate request.

When the user says "sync" or "同步", interpret it as pushing the current task branch, creating/updating a PR, or providing a diff. Do not interpret it as server upload or production overwrite.

After editing, report the current branch, changed files, why the change stayed narrow, validation performed, remaining risk, and whether the user should review, push the branch, open a PR, or start a separate deployment task.

