"""What the user allowed without a dialog: command prefixes and folders."""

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


def folders(context: str, name: str) -> list[str]:
    raw = keychain.read(Reference(context, name).key("folders"))

    return json.loads(raw) if raw else []


def add_folder(context: str, name: str, folder: str) -> None:
    vault.get_secret(context, name)
    current = folders(context, name)

    if folder not in current:
        keychain.write(
            Reference(context, name).key("folders"),
            json.dumps([*current, folder]),
        )


def clear(context: str, name: str) -> None:
    keychain.delete(Reference(context, name).key("rules"))
    keychain.delete(Reference(context, name).key("folders"))


def allows(context: str, name: str, command: list[str]) -> bool:
    return any(command[: len(rule)] == rule for rule in of(context, name))
