---
name: add-secret
description: Use when the user wants to save, register or replace a password, token or key, or when a needed secret does not exist yet.
---

1. Agree on a context and a name (letters, digits, `_ . -`). Suggest the project as context.
2. Call `request_secret`. A native dialog opens and the user types the value.
3. Confirm with the context and name only.

If the dialog cannot open, ask the user to run `secrets-mcp set <context> <name>` in their own terminal.
Do not run that command for them.
