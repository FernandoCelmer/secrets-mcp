"""What the user allowed without a dialog: everything or command prefixes."""

import json

from secrets_mcp import keychain, vault
from secrets_mcp.reference import Reference

ALL_KEY = "*/approval"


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


def allows_all() -> bool:
    return keychain.read(ALL_KEY) is not None


def allow_all() -> None:
    keychain.write(ALL_KEY, "true")


def revoke_all() -> None:
    keychain.delete(ALL_KEY)


def clear(context: str, name: str) -> None:
    keychain.delete(Reference(context, name).key("rules"))


def allows(context: str, name: str, command: list[str]) -> bool:
    return any(command[: len(rule)] == rule for rule in of(context, name))
