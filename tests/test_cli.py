import sys

import pytest

from secrets_mcp import cli, index, rules, vault


def test_set_list_delete(memory, monkeypatch, capsys):
    monkeypatch.setattr(cli.getpass, "getpass", lambda prompt: "value-123")
    cli.main(["set", "xpto", "token"])
    cli.main(["list"])

    assert capsys.readouterr().out == "xpto/token\n"

    cli.main(["delete", "xpto", "token"])

    assert index.read() == {}


def test_allow_and_revoke(memory, approvals):
    vault.set_secret("xpto", "token", "value-123")
    cli.main(["allow", "xpto", "token", "--", sys.executable, "-c"])

    assert rules.of("xpto", "token") == [[sys.executable, "-c"]]

    cli.main(["revoke", "xpto", "token"])

    assert rules.of("xpto", "token") == []


def test_run_passes_exit_code_and_redacts(memory, approvals, capsys):
    vault.set_secret("xpto", "token", "value-123")
    script = "import os, sys; print(os.environ['T']); sys.exit(3)"

    with pytest.raises(SystemExit) as exit_info:
        cli.main(
            [
                "run",
                "xpto",
                "-e",
                "T=token",
                "--",
                sys.executable,
                "-c",
                script,
            ]
        )

    assert exit_info.value.code == 3
    assert capsys.readouterr().out.strip() == "[REDACTED]"


def test_errors_exit_with_message(memory):
    with pytest.raises(SystemExit, match="secrets-mcp: give the command"):
        cli.main(["allow", "xpto", "token"])
