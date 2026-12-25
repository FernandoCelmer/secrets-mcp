"""Storing and reading secrets."""

from secrets_mcp import index, keychain
from secrets_mcp.config import MIN_SECRET_LENGTH
from secrets_mcp.errors import VaultError
from secrets_mcp.reference import Reference


def list_contexts() -> list[str]:
    return sorted(index.read())


def list_secrets(context: str) -> list[str]:
    return index.read().get(context, [])


def exists(context: str, name: str) -> bool:
    return name in list_secrets(context)


def set_secret(context: str, name: str, value: str) -> None:
    reference = Reference(context, name)

    if len(value) < MIN_SECRET_LENGTH:
        raise VaultError(
            f"secret must have at least {MIN_SECRET_LENGTH} characters"
        )

    keychain.delete(reference.key("rules"))
    keychain.write(reference.key("value"), value)
    index.add(reference)


def get_secret(context: str, name: str) -> str:
    reference = Reference(context, name)
    value = keychain.read(reference.key("value"))

    if value is None:
        raise VaultError(f"secret not found: {reference}")

    return value


def delete_secret(context: str, name: str) -> None:
    reference = Reference(context, name)
    keychain.delete(reference.key("value"))
    keychain.delete(reference.key("rules"))
    index.remove(reference)
