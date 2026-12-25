---
title: Python library
---

```bash
pip install git+https://github.com/FernandoCelmer/secrets-mcp
```

```python
import os

import secrets_mcp

token = secrets_mcp.get_secret("xpto", "github_token")

result = secrets_mcp.run_with_secrets(
    "xpto", ["gh", "api", "user"], env={"GITHUB_TOKEN": "github_token"}
)
print(result.exit_code, result.stdout)
```

| Function | Returns |
|----------|---------|
| `set_secret(context, name, value)` | nothing |
| `get_secret(context, name)` | the value |
| `delete_secret(context, name)` | nothing |
| `list_contexts()` | names |
| `list_secrets(context)` | names |
| `run_with_secrets(context, command, env, cwd=None, timeout=60)` | `CommandResult` |

`get_secret` is for your own code. It is not exposed to MCP or to the command line.
All errors derive from `SecretsError`.
