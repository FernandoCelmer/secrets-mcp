---
title: MCP and skills
---

| Tool | What it does |
|------|--------------|
| `list_contexts` | Context names |
| `list_secrets` | Secret names in a context |
| `request_secret` | Opens a native window; you type the value |
| `run_with_secrets` | Runs a command with secrets as environment variables; output is redacted |

No tool returns a secret value.

## Claude Code

```bash
pipx install git+https://github.com/FernandoCelmer/secrets-mcp
claude mcp add --scope user secrets -- secrets-mcp serve
```

## Other clients

```json
{
  "mcpServers": {
    "secrets": {
      "command": "secrets-mcp",
      "args": ["serve"]
    }
  }
}
```

## Skills

| Skill | Purpose |
|-------|---------|
| `use-secrets` | Use a credential without exposing it |
| `add-secret` | Register or replace a secret |
| `audit-secrets` | Review names and find credentials left in files |

```bash
claude plugin marketplace add FernandoCelmer/secrets-mcp
claude plugin install secrets-mcp@secrets-mcp
```
