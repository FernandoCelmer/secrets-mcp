"""Command prefixes the user allowed without a dialog."""

import json

from secrets_mcp import keychain, vault
from secrets_mcp.reference import Reference


def of(context: str, name: str) -> list[list[str]]:
    raw = keychain.read(Reference(context, name).key("rules"))

    return json.loads(raw) if raw else []


def add(context: str, name: str, prefix: list[str]) -> None:
    vault.get_secret(context, name)
    current = of(context, name)

    if prefix not in current:
        keychain.write(
            Reference(context, name).key("rules"),
            json.dumps([*current, prefix]),
        )


def clear(context: str, name: str) -> None:
    keychain.delete(Reference(context, name).key("rules"))


def allows(context: str, name: str, command: list[str]) -> bool:
    return any(command[: len(rule)] == rule for rule in of(context, name))
