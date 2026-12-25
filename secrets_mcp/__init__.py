"""Local secrets for scripts and AI agents."""

from secrets_mcp.errors import (
    CommandError,
    DialogError,
    SecretsError,
    VaultError,
)
from secrets_mcp.results import CommandResult
from secrets_mcp.runner import run as run_with_secrets
from secrets_mcp.vault import (
    delete_secret,
    get_secret,
    list_contexts,
    list_secrets,
    set_secret,
)

__all__ = [
    "CommandError",
    "CommandResult",
    "DialogError",
    "SecretsError",
    "VaultError",
    "delete_secret",
    "get_secret",
    "list_contexts",
    "list_secrets",
    "run_with_secrets",
    "set_secret",
]
