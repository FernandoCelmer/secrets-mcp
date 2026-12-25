"""Whether a command needs the user, and what the user is shown."""

import os
import shlex

from secrets_mcp import dialogs, rules
from secrets_mcp.config import DIALOG_LIMIT
from secrets_mcp.errors import CommandError

BATCH_SUFFIXES = (".bat", ".cmd")


def _is_batch(command: list[str]) -> bool:
    return command[0].lower().endswith(BATCH_SUFFIXES)


def _is_required(
    context: str, command: list[str], env: dict[str, str], folder: str
) -> bool:
    if _is_batch(command):
        return True

    return not all(
        folder in rules.folders(context, name)
        or rules.allows(context, name, command)
        for name in env.values()
    )


def _message(
    context: str,
    command: list[str],
    env: dict[str, str],
    folder: str,
) -> str:
    mapping = "\n".join(
        f"  ${variable} = {context}/{name}" for variable, name in env.items()
    )
    shown = shlex.join(command).replace("\r", "\\r").replace("\n", "\\n")
    message = (
        f"Allow this command to use these secrets?\n\n{mapping}\n\n"
        f"Folder: {folder}\n\n{shown}"
    )

    if len(message) > DIALOG_LIMIT:
        raise CommandError("command is too long to be reviewed by the user")

    return message


def require(
    context: str,
    command: list[str],
    env: dict[str, str],
    cwd: str | None,
) -> None:
    folder = os.path.realpath(cwd or os.getcwd())

    if not _is_required(context, command, env, folder):
        return

    message = _message(context, command, env, folder)

    if _is_batch(command):
        dialogs.confirm(message)
    elif dialogs.approve(message):
        for name in env.values():
            rules.add_folder(context, name, folder)
