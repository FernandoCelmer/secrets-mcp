"""Runs a command with secrets in its environment."""

import os
import re
import shutil
import subprocess

from secrets_mcp import approval, vault
from secrets_mcp.config import (
    DEFAULT_TIMEOUT,
    MAX_TIMEOUT,
    OUTPUT_LIMIT,
)
from secrets_mcp.errors import CommandError
from secrets_mcp.redaction import redact
from secrets_mcp.results import CommandResult

ENV_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def resolve_program(program: str, cwd: str | None = None) -> str:
    if os.path.dirname(program):
        program = os.path.abspath(os.path.join(cwd or os.getcwd(), program))

    found = shutil.which(program)

    if found is None:
        raise CommandError(f"program not found: {program}")

    return found


def run(
    context: str,
    command: list[str],
    env: dict[str, str],
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> CommandResult:
    if not command:
        raise CommandError("command is empty")

    if not env:
        raise CommandError("env is empty: map at least one secret")

    if not 0 < timeout <= MAX_TIMEOUT:
        raise CommandError(f"timeout must be between 1 and {MAX_TIMEOUT}")

    for variable in env:
        if not ENV_NAME.fullmatch(variable):
            raise CommandError(f"invalid environment variable: {variable!r}")

    values = {
        variable: vault.get_secret(context, name)
        for variable, name in env.items()
    }
    command = [resolve_program(command[0], cwd), *command[1:]]

    approval.require(context, command, env, cwd)

    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            env={**os.environ, **values},
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as error:
        raise CommandError(f"command timed out after {timeout}s") from error
    except OSError as error:
        raise CommandError(
            f"could not run command: {error.strerror}"
        ) from error

    secrets = list(values.values())
    stdout, stderr = (
        redact(stream.decode(errors="replace"), secrets)[-OUTPUT_LIMIT:]
        for stream in (result.stdout, result.stderr)
    )

    return CommandResult(
        exit_code=result.returncode, stdout=stdout, stderr=stderr
    )
