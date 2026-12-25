"""Contexts, secrets and approval rules."""

import json
import re

from secrets_mcp import keychain
from secrets_mcp.config import MIN_SECRET_LENGTH, data_dir
from secrets_mcp.errors import VaultError

NAME = re.compile(r"[A-Za-z0-9_.-]{1,64}")


def validate(*names: str) -> None:
    for name in names:
        if not NAME.fullmatch(name):
            raise VaultError(
                f"invalid name: {name!r} (use letters, digits, _ . -)"
            )


def index() -> dict[str, list[str]]:
    path = data_dir() / "index.json"

    if not path.exists():
        return {}

    content: dict[str, list[str]] = json.loads(
        path.read_text(encoding="utf-8")
    )

    return content


def _save_index(content: dict[str, list[str]]) -> None:
    folder = data_dir()
    folder.mkdir(parents=True, exist_ok=True)
    draft = folder / "index.json.tmp"
    draft.write_text(json.dumps(content, indent=2), encoding="utf-8")
    draft.replace(folder / "index.json")


def list_contexts() -> list[str]:
    return sorted(index())


def list_secrets(context: str) -> list[str]:
    return index().get(context, [])


def exists(context: str, name: str) -> bool:
    return name in list_secrets(context)


def set_secret(context: str, name: str, value: str) -> None:
    validate(context, name)

    if len(value) < MIN_SECRET_LENGTH:
        raise VaultError(
            f"secret must have at least {MIN_SECRET_LENGTH} characters"
        )

    keychain.delete(f"{context}/{name}/rules")
    keychain.write(f"{context}/{name}/value", value)

    content = index()
    content[context] = sorted({*content.get(context, []), name})
    _save_index(content)


def get_secret(context: str, name: str) -> str:
    validate(context, name)
    value = keychain.read(f"{context}/{name}/value")

    if value is None:
        raise VaultError(f"secret not found: {context}/{name}")

    return value


def delete_secret(context: str, name: str) -> None:
    validate(context, name)
    keychain.delete(f"{context}/{name}/value")
    keychain.delete(f"{context}/{name}/rules")

    content = index()
    names = [item for item in content.get(context, []) if item != name]

    if names:
        content[context] = names
    else:
        content.pop(context, None)

    _save_index(content)


def rules(context: str, name: str) -> list[list[str]]:
    validate(context, name)
    raw = keychain.read(f"{context}/{name}/rules")

    return json.loads(raw) if raw else []


def add_rule(context: str, name: str, prefix: list[str]) -> None:
    get_secret(context, name)
    current = rules(context, name)

    if prefix not in current:
        keychain.write(
            f"{context}/{name}/rules", json.dumps([*current, prefix])
        )


def clear_rules(context: str, name: str) -> None:
    validate(context, name)
    keychain.delete(f"{context}/{name}/rules")


def is_allowed(context: str, name: str, command: list[str]) -> bool:
    return any(command[: len(rule)] == rule for rule in rules(context, name))
