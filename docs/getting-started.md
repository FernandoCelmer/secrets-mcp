---
title: Getting started
---

## Install

```bash
pipx install git+https://github.com/FernandoCelmer/secrets-mcp
claude mcp add --scope user secrets -- secrets-mcp serve
```

On Ubuntu also run `sudo apt install zenity gnome-keyring`.

## Save a secret

A context groups the secrets of one project or client.

```bash
secrets-mcp set xpto github_token
```

The value is typed in a hidden prompt. The agent can also call `request_secret`, which opens
a native window.

## Use it

Ask: "Use `github_token` from context `xpto` and call `gh api user`." A window shows the
command and the secrets it will receive. Allow it or deny it.
