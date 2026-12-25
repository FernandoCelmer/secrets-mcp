---
title: Architecture
---

```
AI client ──stdio──> server ──> tools ──> runner ──> child process
                                  │         │  └───> redaction
                                  │         └──────> dialogs  <── user
                                  └──> vault ──> keychain ──> OS
CLI, library <── user ───────────────┘
```

## Responsibilities

| Module | Owns | Does not |
|--------|------|----------|
| `server` | Building the server and its instructions | Hold logic |
| `tools/` | MCP schema, annotations, moving blocking work off the loop | Touch the keychain directly |
| `runner` | Validation, approval, execution, output redaction | Store anything |
| `vault` | Contexts, names, rules, the index file | Know the operating system |
| `keychain` | Choosing the OS secure store, blobs, chunking | Know contexts |
| `dialogs/` | One module per operating system | Decide what needs approval |
| `redaction` | Masking values and their encodings | Read secrets |
| `cli` | `serve` and the commands for the human | Print values |
| `__init__` | Public library API | Add behaviour |

## Data

- Values and approval rules: OS keychain, service `secrets-mcp`, split in chunks because
  Windows Credential Manager limits the size of an entry.
- Names: `index.json` in `~/.config/secrets-mcp` (`%APPDATA%\secrets-mcp` on Windows).
  `SECRETS_MCP_HOME` overrides the folder.
