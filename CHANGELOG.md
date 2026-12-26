# Changelog

## v0.5.0 — 2026-12-26

### Bug Fixes
- **keychain:** use /usr/bin/security on macOS to stop password prompts (#35)

## v0.4.0 — 2026-12-26

### Breaking Changes
- **approval:** run commands without asking for approval (#30)

## v0.3.0 — 2026-12-26

### Features
- **approval:** ask once, for every secret (#25)

## v0.2.0 — 2026-12-25

### Features
- **approval:** allow secrets always in a folder from the dialog (#20)

## v0.1.1 — 2026-12-25

### Bug Fixes
- accept short secrets and let the docs deploy be verified (#15)

### Refactoring
- give vault, rules, index and approval one responsibility each (#13)

## v0.1.0 — 2026-12-25

### Features
- **plugin:** add the plugin manifest, skills and client examples
- **library:** publish the typed Python API
- **cli:** add the secrets-mcp command
- **mcp:** expose tools that never return a secret value
- **runner:** run commands with injected secrets and redacted output
- **dialogs:** add native approval and input windows for macOS, Windows and Linux
- **vault:** store secrets in the secure store of each operating system

### Docs
- add README, documentation site and project guides

### Tests
- cover vault, keychain, dialogs, runner, server, CLI and library

### Build
- set up packaging, code quality and project metadata

### CI
- test on macOS, Windows and Linux, release and publish docs

## v0.1.0 (unreleased)

### Features
- MCP tools to list, capture and use secrets without returning values
- `secrets-mcp` command line with approval rules
- Python library API, typed
- Documentation site
- macOS, Windows and Linux support
- Claude Code plugin with three skills
