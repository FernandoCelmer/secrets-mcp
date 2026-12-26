import sys

import pytest

from secrets_mcp import runner, vault
from secrets_mcp.errors import CommandError

SECRET = "s3cr3t-Value/+ 42"
PYTHON = sys.executable
PRINT = "import os; v = os.environ['T']; print(v); print(v.encode().hex())"


@pytest.fixture(autouse=True)
def secret(memory):
    vault.set_secret("xpto", "token", SECRET)


def test_output_is_redacted():
    result = runner.run("xpto", [PYTHON, "-c", PRINT], {"T": "token"})

    assert result.exit_code == 0
    assert result.stdout.split() == ["[REDACTED]", "[REDACTED]"]


@pytest.mark.parametrize(
    ("command", "env", "timeout"),
    [
        ([], {"T": "token"}, 60),
        ([PYTHON], {}, 60),
        ([PYTHON], {"1BAD": "token"}, 60),
        ([PYTHON], {"T": "token"}, 0),
        (["no-such-program-here"], {"T": "token"}, 60),
    ],
)
def test_invalid_requests(command, env, timeout):
    with pytest.raises(CommandError):
        runner.run("xpto", command, env, timeout=timeout)


def test_timeout():
    script = "import time; time.sleep(5)"

    with pytest.raises(CommandError):
        runner.run("xpto", [PYTHON, "-c", script], {"T": "token"}, timeout=1)
