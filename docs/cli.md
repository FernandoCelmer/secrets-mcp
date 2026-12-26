---
title: Command line
---

```bash
secrets-mcp set xpto github_token
secrets-mcp list
secrets-mcp run xpto -e GITHUB_TOKEN=github_token -- gh api user
secrets-mcp delete xpto github_token
```

| Command | Effect |
|---------|--------|
| `serve` | MCP server over stdio |
| `set` | Save a secret typed in a hidden prompt |
| `list` | Names only |
| `run` | Run the command after `--` with secrets; same redaction as MCP |
| `delete` | Remove a secret |

No command prints a value. `run` returns the exit code of the program.
