"""Native dialogs, the only channel between the user and the server."""

import os
import subprocess
import sys

from secrets_mcp.config import DIALOG_TIMEOUT
from secrets_mcp.dialogs import linux, macos, windows
from secrets_mcp.errors import DialogError

BACKENDS = {"darwin": macos, "win32": windows, "linux": linux}


def _show(kind: str, message: str) -> str:
    backend = BACKENDS.get(sys.platform)

    if backend is None:
        raise DialogError(f"unsupported platform: {sys.platform}")

    command, extra = getattr(backend, kind)(message)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            encoding="utf-8",
            env={**os.environ, **extra},
            timeout=DIALOG_TIMEOUT,
        )
    except FileNotFoundError as error:
        raise DialogError(f"dialog program not found: {command[0]}") from error
    except subprocess.TimeoutExpired as error:
        raise DialogError("dialog timed out") from error

    if result.returncode != 0:
        raise DialogError("denied or cancelled by user")

    return result.stdout.removesuffix("\n")


def ask_secret(message: str) -> str:
    return _show("ask", message)


def confirm(message: str) -> None:
    _show("confirm", message)
