# Project name

Stack: [language, framework, runtime]

## Commands

- Install: none (the checks use the Python 3 standard library)
- Develop: none
- Lint: `python3 scripts/check_template.py lint`
- Typecheck: `python3 scripts/check_template.py typecheck`
- Test: `python3 scripts/check_template.py test`
- Build: none

Replace these with the project's own commands when the stack is chosen. Keep them the same as `.github/workflows/ci.yml`.

## Repository map

- `src/`: application code
- `tests/`: tests
- `scripts/`: template checks used by CI
- `.github/workflows/`: CI

## Invariants

- Do not duplicate code-owned values in prose. Link to the source of truth instead.
- When a decision is replaced, mark the old entry Superseded and record the replacement in the same PR. See [DECISIONS.md](DECISIONS.md).
- Record invalidation conditions in [TROUBLESHOOTING.md](TROUBLESHOOTING.md): `Applies when` and `Stops applying when`.
- Prefer a test or automated check over adding prose to this file.

## References

- Decisions: [DECISIONS.md](DECISIONS.md)
- Policies: [POLICIES.md](POLICIES.md)
- Known issues: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

`CLAUDE.md` and other agent files should read this file.
