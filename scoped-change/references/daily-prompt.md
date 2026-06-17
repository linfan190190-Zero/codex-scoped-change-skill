# Daily Scoped Change Prompt

Use this when asking Codex to change website, app, UI, API, or repository code:

```text
$scoped-change

Task: <describe the specific change>

Scope limits:
- Only change files directly related to this task.
- Do not change deployment config, dependencies, lockfiles, environment files, CI/CD, database migrations, or unrelated pages.
- Do not overwrite the full project.
- Do not rewrite whole files unless needed for this exact task.
- Do not format the whole project.
- Do not deploy production.
- Do not upload files to a server.
- Do not overwrite production.
- If the scope must expand, stop and explain why, which files need to change, and what could break.

Workflow:
1. Inspect git status first.
2. If on main/master/production/prod/stable/release, create a codex/<task> branch first.
3. Make the narrow change.
4. Validate locally.
5. Report a diff summary.
6. Only push the current task branch if I explicitly say to sync/push the branch.
```

Short version:

```text
$scoped-change Fix this UI issue. Use a task branch, change only related files, do not deploy, do not upload to a server, and report the diff.
```

