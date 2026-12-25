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
        dialogs.confirm("message")


def test_unsupported_platform(monkeypatch):
    monkeypatch.setattr(dialogs.sys, "platform", "sunos5")

    with pytest.raises(DialogError):
        dialogs.confirm("message")


@pytest.mark.parametrize(
    ("output", "always"),
    [("Always in this folder\n", True), ("Allow once\n", False)],
)
def test_approve(platform, monkeypatch, output, always):
    answer(monkeypatch, 0, output)

    assert dialogs.approve("message") is always


def test_zenity_extra_button_exits_with_one(monkeypatch):
    monkeypatch.setattr(dialogs.sys, "platform", "linux")
    answer(monkeypatch, 1, "Always in this folder\n")

    assert dialogs.approve("message") is True


def test_approve_denied(platform, monkeypatch):
    answer(monkeypatch, 1)

    with pytest.raises(DialogError):
        dialogs.approve("message")
