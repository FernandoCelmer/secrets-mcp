---
title: Security and limits
---

## Guarantees

- No tool returns a secret value.
- Values are not written to files by this project.
- A command runs with secrets only after approval in a native dialog, or by a rule the
  user saved, or in a folder where the user chose **Always in this folder**.
- Output is redacted for plain text, base64, hex, URL and JSON encodings.

## Storage

| System | Secure store | Protection |
|--------|--------------|------------|
| macOS | Keychain (login) | Encrypted by the OS, unlocked with your session, not synced to iCloud |
| Windows | Credential Manager | DPAPI, local machine only, no roaming |
| Ubuntu / Linux | Secret Service, libsecret or KWallet | Encrypted keyring, unlocked with your session |

There is no plain-text fallback: without a secure store the command fails. The store is chosen
in code, so `PYTHON_KEYRING_BACKEND` and keyring configuration files are ignored.

## Limits

- A command that reverses, splits or encrypts a value, or writes it to a file or sends it
  over the network, defeats redaction. Read the approval dialog.
- An AI with unrestricted shell access runs as your user. It can read the keychain or edit
  this code. Restrict it with your client's permission rules.
- A rule trusts every command that starts with its prefix, in any folder. Keep prefixes
  narrow. Never allow a shell, an interpreter or a tool that runs project files.
- **Always in this folder** trusts every command, run from that exact folder, with those
  secrets. An agent can then use them without you seeing the command. `secrets-mcp rules`
  shows the folders and `secrets-mcp revoke` removes them.
- Batch files on Windows always ask for approval.
- Processes of the same user can read the environment of the child process.

## Reporting a vulnerability

Use a private
[security advisory](https://github.com/FernandoCelmer/secrets-mcp/security/advisories/new).
Do not open a public issue, and never include a real secret.
