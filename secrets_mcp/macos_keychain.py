"""macOS keychain through /usr/bin/security, so no Python build owns an item.

Items written by older versions belong to the Python binary that wrote them.
Each one moves over the first time it is read.
"""

import base64
import subprocess
from contextlib import suppress

from keyring.backend import KeyringBackend
from keyring.backends import macOS
from keyring.errors import KeyringError, PasswordDeleteError, PasswordSetError

SECURITY = "/usr/bin/security"
ACCOUNT_SUFFIX = "-cli"
NOT_FOUND = 44


def _security(
    *arguments: str, commands: str | None = None
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [SECURITY, *arguments],
        input=commands,
        capture_output=True,
        encoding="utf-8",
    )


def _find(service: str, username: str) -> str | None:
    result = _security(
        "find-generic-password",
        "-s",
        service,
        "-a",
        username + ACCOUNT_SUFFIX,
        "-w",
    )

    if result.returncode == NOT_FOUND:
        return None

    if result.returncode != 0:
        raise KeyringError(result.stderr.strip())

    return base64.b64decode(result.stdout.strip()).decode()


class Keyring(KeyringBackend):
    priority = 5

    def __init__(self) -> None:
        super().__init__()
        self.legacy = macOS.Keyring()

    def get_password(self, service: str, username: str) -> str | None:
        value = _find(service, username)

        if value is not None:
            return value

        old: str | None = self.legacy.get_password(service, username)

        if old is not None:
            self.set_password(service, username, old)
            self._delete_legacy(service, username)

        return old

    def set_password(self, service: str, username: str, password: str) -> None:
        encoded = base64.b64encode(password.encode()).decode()
        account = username + ACCOUNT_SUFFIX
        _security(
            "-i",
            commands=f'add-generic-password -U -s "{service}" '
            f'-a "{account}" -w "{encoded}"\n',
        )

        if _find(service, username) != password:
            raise PasswordSetError("security did not store the item")

    def delete_password(self, service: str, username: str) -> None:
        result = _security(
            "delete-generic-password",
            "-s",
            service,
            "-a",
            username + ACCOUNT_SUFFIX,
        )

        if result.returncode not in (0, NOT_FOUND):
            raise PasswordDeleteError(result.stderr.strip())

        self._delete_legacy(service, username)

    def _delete_legacy(self, service: str, username: str) -> None:
        with suppress(KeyringError):
            self.legacy.delete_password(service, username)
