---
title: Let your AI use secrets without handing them over
description: Local MCP server, CLI and Python library that keep secrets in the OS keychain.
---

Your AI agent needs your API keys. It does not need to read them.

Paste a token into a chat and it lives in the history, in logs and in the model context.
`secrets-mcp` keeps it in the keychain of your own machine. The agent asks for it by name,
you approve the command in a native window, and the output comes back redacted.

[Get started](getting-started.md){ .md-button } [GitHub](https://github.com/FernandoCelmer/secrets-mcp)

## Why

| | Pasting in chat | `.env` file | secrets-mcp |
|---|---|---|---|
| Value enters the model context | yes | when the agent reads the file | not through its tools; output is redacted |
| Value stored in plain text | chat history | yes | no, OS keychain |
| Approval per command | no | no | yes, native window |
| Separated by project | no | per folder | contexts |
| Needs a server or account | no | no | no |

## Platforms

| System | Storage | Windows for typing and approving |
|--------|---------|----------------------------------|
| macOS | Keychain | built in |
| Windows | Credential Manager | built in (PowerShell) |
| Ubuntu / Linux | Secret Service (GNOME Keyring) | `sudo apt install zenity gnome-keyring` |

## Limits

> This prevents accidental exposure in prompts and logs. It is not a sandbox: an AI with
> an unrestricted shell runs as your user and can reach the keychain by itself.

Read [security](security.md) before trusting it with production credentials.
