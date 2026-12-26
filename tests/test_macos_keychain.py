import subprocess
import sys

import pytest

if sys.platform != "darwin":
    pytest.skip("macOS only", allow_module_level=True)

from secrets_mcp import macos_keychain


class Legacy:
    def __init__(self, items):
        self.items = items

    def get_password(self, service, username):
        return self.items.get((service, username))

    def delete_password(self, service, username):
        self.items.pop((service, username), None)


@pytest.fixture
def store(monkeypatch):
    items = {}

    def fake(*arguments, commands=None):
        words = commands.replace('"', "").split() if commands else arguments
        action = words[0]
        options = dict(zip(words[1:], words[2:], strict=False))
        key = options.get("-s"), options.get("-a")
        code, output = 0, ""

        if action == "add-generic-password":
            items[key] = options["-w"]
        elif key not in items:
            code = macos_keychain.NOT_FOUND
        elif action == "delete-generic-password":
            del items[key]
        else:
            output = items[key]

        return subprocess.CompletedProcess(words, code, output, "")

    monkeypatch.setattr(macos_keychain, "_security", fake)

    return items


def test_roundtrip(store):
    keyring = macos_keychain.Keyring()
    keyring.legacy = Legacy({})
    keyring.set_password("service", "user", "senha çãõ")

    assert keyring.get_password("service", "user") == "senha çãõ"

    keyring.delete_password("service", "user")

    assert keyring.get_password("service", "user") is None


def test_old_item_moves_over(store):
    keyring = macos_keychain.Keyring()
    keyring.legacy = Legacy({("service", "user"): "old"})

    assert keyring.get_password("service", "user") == "old"
    assert keyring.legacy.items == {}
    assert keyring.get_password("service", "user") == "old"
