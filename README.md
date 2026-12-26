# repo-starter

Minimal AI-coding workflow starter for new Teigma Labs repositories. It gives coding agents a lean map of the repo, and keeps decisions, policies, and known issues in separate files.

## Use this template

On GitHub, choose **Use this template**. Or:

```bash
gh repo create <owner>/<repo> --template teigmalabs/repo-starter --private
```

## Customize

- [ ] Set the project name, stack, commands, and repository map in `AGENTS.md`.
- [ ] Replace the lint, typecheck, and test commands in `.github/workflows/ci.yml` with the stack's commands. The comments there show Laravel, NestJS, Python, and frontend swaps.
- [ ] Keep `CLAUDE.md` as a pointer to `AGENTS.md`.
- [ ] Replace the `D-001`, `P-001`, and troubleshooting templates when there is a real entry. Mark a replaced decision Superseded in the same PR.

## Checks

```bash
python3 scripts/check_template.py lint
python3 scripts/check_template.py typecheck
python3 scripts/check_template.py test
```

These baseline checks confirm the template files, entry fields, and relative links. CI runs the same three commands.
