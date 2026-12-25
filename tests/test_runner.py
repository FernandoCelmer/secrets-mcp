import sys

import pytest

from secrets_mcp import dialogs, rules, runner, vault
from secrets_mcp.errors import CommandError, DialogError

SECRET = "s3cr3t-Value/+ 42"
PYTHON = sys.executable
PRINT = "import os; v = os.environ['T']; print(v); print(v.encode().hex())"


@pytest.fixture(autouse=True)
def secret(memory):
    vault.set_secret("xpto", "token", SECRET)


def test_output_is_redacted(approvals):
    result = runner.run("xpto", [PYTHON, "-c", PRINT], {"T": "token"})

    assert result.exit_code == 0
    assert result.stdout.split() == ["[REDACTED]", "[REDACTED]"]
    assert len(approvals) == 1
    assert SECRET not in approvals[0]


def test_denied_command_does_not_run(denial, tmp_path):
    marker = tmp_path / "ran"
    script = f"open({str(marker)!r}, 'w')"

    with pytest.raises(DialogError):
        runner.run("xpto", [PYTHON, "-c", script], {"T": "token"})

    assert not marker.exists()


def test_rule_skips_the_dialog(denial):
    rules.add("xpto", "token", [PYTHON, "-c"])

    result = runner.run("xpto", [PYTHON, "-c", "pass"], {"T": "token"})

    assert result.exit_code == 0


def test_newlines_cannot_forge_dialog_lines(approvals):
    runner.run("xpto", [PYTHON, "-c", "pass\n\npass"], {"T": "token"})

    assert "pass\\n\\npass" in approvals[0]


@pytest.mark.parametrize(
    ("command", "env", "timeout"),
    [
        ([], {"T": "token"}, 60),
        ([PYTHON], {}, 60),
        ([PYTHON], {"1BAD": "token"}, 60),
        ([PYTHON], {"T": "token"}, 0),
        (["no-such-program-here"], {"T": "token"}, 60),
        ([PYTHON, "-c", "x" * 3000], {"T": "token"}, 60),
    ],
)
def test_invalid_requests(approvals, command, env, timeout):
    with pytest.raises(CommandError):
        runner.run("xpto", command, env, timeout=timeout)

    assert approvals == []


def test_timeout(approvals):
    script = "import time; time.sleep(5)"

    with pytest.raises(CommandError):
        runner.run("xpto", [PYTHON, "-c", script], {"T": "token"}, timeout=1)


def test_always_skips_the_dialog_in_that_folder_only(monkeypatch, tmp_path):
    asked = []
    monkeypatch.setattr(
        dialogs, "approve", lambda message: asked.append(message) or True
    )
    other = tmp_path / "other"
    other.mkdir()

    for folder in (tmp_path, tmp_path, other):
        runner.run("xpto", [PYTHON, "-c", "pass"], {"T": "token"}, str(folder))

    assert len(asked) == 2


def test_replacing_the_secret_drops_the_folder(denial, tmp_path):
    rules.add_folder("xpto", "token", str(tmp_path.resolve()))
    vault.set_secret("xpto", "token", SECRET)

    with pytest.raises(DialogError):
        runner.run("xpto", [PYTHON], {"T": "token"}, str(tmp_path))
