---
title: Architecture
---

```
AI client ──stdio──> server ──> tools ──> runner ──> child process
                                  │         │  └───> redaction
                                  └──> vault ──> keychain ──> OS
                                         └─────> index
CLI, library <── user ───────────────┘
```

## Responsibilities

| Module | Owns | Does not |
|--------|------|----------|
| `server` | Building the server and its instructions | Hold logic |
| `tools/` | MCP schema, annotations, moving blocking work off the loop | Touch the keychain directly |
| `runner` | Validation, execution, output redaction | Store secrets |
| `vault` | Storing and reading secrets | Know the operating system |
| `index` | The file with names | See values |
| `reference` | A validated `context/name` | Do input or output |
| `macos_keychain` | The macOS store, through `/usr/bin/security` | Chunking |
| `keychain` | Choosing the OS secure store, blobs, chunking | Know contexts |
| `dialogs/` | One module per operating system | Decide what to ask |
| `redaction` | Masking values and their encodings | Read secrets |
| `cli` | `serve` and the commands for the human | Print values |
| `__init__` | Public library API | Add behaviour |

## Data

- Values: OS keychain, service `secrets-mcp`, split in chunks because
  Windows Credential Manager limits the size of an entry.
- Names: `index.json` in `~/.config/secrets-mcp` (`%APPDATA%\secrets-mcp` on Windows).
  `SECRETS_MCP_HOME` overrides the folder.
