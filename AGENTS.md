# AGENTS.md

Rules for AI agents and new contributors.

## Invariants

- No tool, log, exception or dialog may carry a secret value.
- Never add a tool that reads a value.
- Every new execution path goes through approval and redaction.
- Tests use the in-memory keyring. Only tests marked `integration` touch the real one.

## Code

- No comments that narrate the code. Short docstrings are fine.
- Blank lines separate logical blocks.
- Follow the module responsibilities in `docs/architecture.md`.
- `make check` before every pull request.

## Git

Conventional Commits, one concern per commit, git-flow branches. See `CONTRIBUTING.md`.
