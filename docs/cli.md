---
title: Command line
---

```bash
secrets-mcp set xpto github_token
secrets-mcp list
secrets-mcp run xpto -e GITHUB_TOKEN=github_token -- gh api user
secrets-mcp allow xpto github_token -- gh api
secrets-mcp rules xpto github_token
secrets-mcp revoke xpto github_token
secrets-mcp delete xpto github_token
```

| Command | Effect |
|---------|--------|
| `serve` | MCP server over stdio |
| `set` | Save a secret typed in a hidden prompt |
| `list` | Names only |
| `run` | Run the command after `--` with secrets; same approval and redaction as MCP |
| `allow` | Stop asking for commands that start with the prefix after `--` |
| `rules`, `revoke` | Show or remove those prefixes and the folders allowed in the approval window |
| `delete` | Remove a secret and its rules |

No command prints a value. `run` returns the exit code of the program.
