import subprocess

import pytest

from secrets_mcp import dialogs
from secrets_mcp.errors import DialogError


@pytest.fixture(params=["darwin", "win32", "linux"])
def platform(request, monkeypatch):
    monkeypatch.setattr(dialogs.sys, "platform", request.param)

    return request.param


def answer(monkeypatch, code, output=""):
    calls = []

    def fake(command, **options):
        calls.append(command)

        return subprocess.CompletedProcess(command, code, output, "")

    monkeypatch.setattr(dialogs.subprocess, "run", fake)

    return calls


def test_ask_returns_the_typed_value(platform, monkeypatch):
    answer(monkeypatch, 0, "typed\n")

    assert dialogs.ask_secret("message") == "typed"


def test_cancel_is_a_denial(platform, monkeypatch):
    answer(monkeypatch, 1)

    with pytest.raises(DialogError):
        dialogs.ask_secret("message")


def test_unsupported_platform(monkeypatch):
    monkeypatch.setattr(dialogs.sys, "platform", "sunos5")

    with pytest.raises(DialogError):
        dialogs.ask_secret("message")
