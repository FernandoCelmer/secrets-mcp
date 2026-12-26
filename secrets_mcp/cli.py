"""The secrets-mcp command: the server and the tools for the human."""

import argparse
import getpass
import shlex
import sys
from collections.abc import Callable
from importlib.metadata import version

from secrets_mcp import dialogs, rules, runner, server, vault
from secrets_mcp.config import DEFAULT_TIMEOUT
from secrets_mcp.errors import CommandError, SecretsError, VaultError


def serve_command(_: argparse.Namespace) -> None:
    server.main()


def set_command(args: argparse.Namespace) -> None:
    value = getpass.getpass(f"{args.context}/{args.name}: ")
    vault.set_secret(args.context, args.name, value)


def list_command(args: argparse.Namespace) -> None:
    for context in vault.list_contexts():
        if args.context in (None, context):
            for name in vault.list_secrets(context):
                print(f"{context}/{name}")


def delete_command(args: argparse.Namespace) -> None:
    vault.delete_secret(args.context, args.name)


def run_command(args: argparse.Namespace) -> None:
    env = {}

    for mapping in args.env:
        variable, separator, name = mapping.partition("=")

        if not separator:
            raise CommandError(f"use -e VARIABLE=secret_name, got {mapping!r}")

        env[variable] = name

    result = runner.run(args.context, args.command, env, timeout=args.timeout)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    sys.exit(result.exit_code)


def allow_command(args: argparse.Namespace) -> None:
    if not args.command:
        raise VaultError("give the command prefix after --")

    prefix = [runner.resolve_program(args.command[0]), *args.command[1:]]
    dialogs.confirm(
        f"Always allow {args.context}/{args.name} for commands starting "
        f"with:\n\n{shlex.join(prefix)}"
    )
    rules.add(args.context, args.name, prefix)


def rules_command(args: argparse.Namespace) -> None:
    for rule in rules.of(args.context, args.name):
        print(shlex.join(rule))

    if rules.allows_all():
        print("any command, any secret")


def revoke_command(args: argparse.Namespace) -> None:
    if args.all:
        rules.revoke_all()
    elif args.context and args.name:
        rules.clear(args.context, args.name)
    else:
        raise VaultError("give a context and a name, or --all")


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(
        prog="secrets-mcp",
        description="Use secrets from the OS keychain without showing them.",
    )
    root.add_argument(
        "--version", action="version", version=version("secrets-mcp")
    )
    commands = root.add_subparsers(required=True)

    def add(
        label: str,
        handler: Callable[[argparse.Namespace], None],
        text: str,
        *positionals: str,
    ) -> argparse.ArgumentParser:
        command = commands.add_parser(label, help=text)
        command.set_defaults(handler=handler)

        for positional in positionals:
            command.add_argument(positional)

        return command

    add("serve", serve_command, "run the MCP server over stdio")
    add("set", set_command, "save a secret", "context", "name")
    add("list", list_command, "list secret names").add_argument(
        "context", nargs="?"
    )
    add("delete", delete_command, "delete a secret", "context", "name")

    execution = add(
        "run", run_command, "run a command after --, with secrets", "context"
    )
    execution.add_argument(
        "-e", "--env", action="append", default=[], metavar="VAR=NAME"
    )
    execution.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)

    add(
        "allow",
        allow_command,
        "skip approval for the command prefix after --",
        "context",
        "name",
    )
    add(
        "rules",
        rules_command,
        "show what runs without approval",
        "context",
        "name",
    )
    revoke = add("revoke", revoke_command, "ask for approval again")
    revoke.add_argument("context", nargs="?")
    revoke.add_argument("name", nargs="?")
    revoke.add_argument("--all", action="store_true")

    return root


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    command: list[str] = []

    if not argv:
        argv = ["--help"] if sys.stdin.isatty() else ["serve"]

    if "--" in argv:
        split = argv.index("--")
        argv, command = argv[:split], argv[split + 1 :]

    args = parser().parse_args(argv)
    args.command = command

    try:
        args.handler(args)
    except SecretsError as error:
        sys.exit(f"secrets-mcp: {error}")
