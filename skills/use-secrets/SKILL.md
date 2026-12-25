---
name: use-secrets
description: Use when a task needs a password, token, API key or other credential, such as calling an authenticated API, logging into a registry or connecting to a database. Runs the command through secrets-mcp so the value never reaches the conversation.
---

1. Call `list_contexts`, then `list_secrets` for the context the user named. If the context is unclear, ask which one.
2. If the secret is missing, follow the `add-secret` skill.
3. Call `run_with_secrets` with the command as an argument list and `env` mapping variable names to secret names.
4. Prefer a program that reads the variable itself (`gh`, `aws`, `psql` with `PGPASSWORD`). Do not use a shell only to expand the variable.
5. Report the exit code and the relevant output.

Never:

- ask for the value in chat, or repeat one the user pasted;
- print, encode, split or write a secret;
- read the keychain or this server's files by any other route;
- retry with a different command after the user denies one.

If the user pasted a secret in chat, tell them it is now in the history and should be rotated.
