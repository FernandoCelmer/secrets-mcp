<h1 align="center">secrets-mcp</h1>

<p align="center"><strong>Let your AI use secrets without ever handing them over.</strong></p>

<p align="center">
  <a href="https://github.com/FernandoCelmer/secrets-mcp/actions/workflows/ci.yml"><img src="https://github.com/FernandoCelmer/secrets-mcp/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.10%20%E2%80%93%203.13-blue" alt="Python 3.10 to 3.13">
  <img src="https://img.shields.io/badge/os-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey" alt="macOS, Windows, Linux">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT"></a>
  <a href="https://www.tensorblock.co/mcp/servers/github-fernandocelmer-secrets-mcp-0c5c2a19"><img src="https://mcp-index.tensorblock.co/v1/servers/github-fernandocelmer-secrets-mcp-0c5c2a19/badge.svg" alt="Indexed on TensorBlock MCP Index" /></a>
</p>

<p align="center"><a href="https://fernandocelmer.github.io/secrets-mcp/">Documentation</a></p>

---

Your AI agent needs your API keys. It does not need to read them.

Paste a token into a chat and it lives in the history, in logs and in the model context.
`secrets-mcp` keeps it in the keychain of your own machine. The agent asks for it by name,
the command runs with it and the output comes back redacted.

**One package, three ways to use it:** MCP server, command line and Python library.

## Quick start

```bash
pipx install git+https://github.com/FernandoCelmer/secrets-mcp
claude mcp add --scope user secrets -- secrets-mcp serve
```

Save a secret in your own terminal, then ask the agent to use it:

```bash
secrets-mcp set xpto github_token
```

> "Use `github_token` from context `xpto` and call `gh api user`."

## Why

| | Pasting in chat | `.env` file | secrets-mcp |
|---|---|---|---|
| Value enters the model context | yes | when the agent reads the file | not through its tools; output is redacted |
| Value stored in plain text | chat history | yes | no, OS keychain |
| Redacted output | no | no | yes |
| Separated by project | no | per folder | contexts |
| Needs a server or account | no | no | no |

> This prevents accidental exposure in prompts and logs. It is not a sandbox: an AI with
> an unrestricted shell runs as your user and can reach the keychain by itself.

## MCP tools

| Tool | What it does |
|------|--------------|
| `list_contexts` | Context names |
| `list_secrets` | Secret names in a context |
| `request_secret` | Opens a native window; you type the value |
| `run_with_secrets` | Runs a command with secrets as environment variables; output is redacted |

No tool returns a secret value.

## Command line

```bash
secrets-mcp set xpto github_token
secrets-mcp list
secrets-mcp run xpto -e GITHUB_TOKEN=github_token -- gh api user
secrets-mcp delete xpto github_token
```

## Python library

```python
import os

import secrets_mcp

token = secrets_mcp.get_secret("xpto", "github_token")

result = secrets_mcp.run_with_secrets(
    "xpto", ["gh", "api", "user"], env={"GITHUB_TOKEN": "github_token"}
)
print(result.exit_code, result.stdout)
```

## Platforms

| System | Storage | Window for typing |
|--------|---------|----------------------------------|
| macOS | Keychain | built in |
| Windows | Credential Manager | built in (PowerShell) |
| Ubuntu / Linux | Secret Service (GNOME Keyring) | `sudo apt install zenity gnome-keyring` |

## Claude Code plugin

Adds the `use-secrets`, `add-secret` and `audit-secrets` skills. Install the package first.

```bash
claude plugin marketplace add FernandoCelmer/secrets-mcp
claude plugin install secrets-mcp@secrets-mcp
```

## More

- [Architecture](docs/architecture.md)
- [Security and limits](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
