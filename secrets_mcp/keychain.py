"""Blob storage on the secure store of each operating system.

The backend is chosen here, so keyring configuration files and
environment variables cannot redirect secrets elsewhere.
"""

import sys
from functools import cache
from importlib import import_module
from itertools import count

from keyring.backend import KeyringBackend
from keyring.errors import KeyringError

from secrets_mcp.config import CHUNK_SIZE, SERVICE
from secrets_mcp.errors import VaultError

BACKENDS = {
    "darwin": (("secrets_mcp.macos_keychain", "Keyring"),),
    "win32": (("keyring.backends.Windows", "WinVaultKeyring"),),
    "linux": (
        ("keyring.backends.SecretService", "Keyring"),
        ("keyring.backends.libsecret", "Keyring"),
        ("keyring.backends.kwallet", "DBusKeyring"),
    ),
}


@cache
def backend() -> KeyringBackend:
    for module, name in BACKENDS.get(sys.platform, ()):
        candidate = getattr(import_module(module), name)

        if not candidate.viable:
            continue

        store: KeyringBackend = candidate()

        if sys.platform == "win32":
            store.persist = "local machine"  # type: ignore[attr-defined]

        return store

    raise VaultError(f"no secure store available on {sys.platform}")


def _target(key: str, position: int) -> str:
    return f"{SERVICE}:{key}/{position}"


def _get(key: str, position: int) -> str | None:
    try:
        return backend().get_password(_target(key, position), SERVICE)
    except KeyringError as error:
        raise VaultError(f"keychain read failed: {error}") from error


def read(key: str) -> str | None:
    parts: list[str] = []

    for position in count():
        part = _get(key, position)

        if part is None:
            break

        parts.append(part)

    return "".join(parts) if parts else None


def write(key: str, value: str) -> None:
    delete(key)

    try:
        for position, start in enumerate(range(0, len(value), CHUNK_SIZE)):
            backend().set_password(
                _target(key, position),
                SERVICE,
                value[start : start + CHUNK_SIZE],
            )
    except KeyringError as error:
        raise VaultError(f"keychain write failed: {error}") from error


def delete(key: str) -> None:
    for position in count():
        if _get(key, position) is None:
            break

        try:
            backend().delete_password(_target(key, position), SERVICE)
        except KeyringError as error:
            raise VaultError(f"keychain delete failed: {error}") from error
