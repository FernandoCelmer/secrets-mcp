---
name: audit-secrets
description: Use when the user wants to review which secrets exist, find unused or duplicated names, or check that a project keeps credentials out of its files.
---

1. Call `list_contexts` and `list_secrets` for each one. Report names only.
2. In the project, search tracked files for hardcoded credentials and `.env` files. Report file and line, never the value.
3. For each finding, propose a context and name, then follow `add-secret`. Recommend rotating anything that was committed.
4. Approval rules are reviewed by the user with `secrets-mcp rules <context> <name>` and removed with `secrets-mcp revoke <context> <name>`.
