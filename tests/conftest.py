import pytest
from keyring.backend import KeyringBackend

from secrets_mcp import dialogs, keychain
from secrets_mcp.errors import DialogError


class MemoryKeyring(KeyringBackend):
    priority = 1

    def __init__(self):
        self.items = {}

    def set_password(self, service, username, password):
        self.items[service, username] = password

    def get_password(self, service, username):
        return self.items.get((service, username))

    def delete_password(self, service, username):
        del self.items[service, username]


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("SECRETS_MCP_HOME", str(tmp_path))

    return tmp_path


@pytest.fixture
def memory(monkeypatch):
    store = MemoryKeyring()
    monkeypatch.setattr(keychain, "backend", lambda: store)

    return store


@pytest.fixture
def approvals(monkeypatch):
    asked = []
    monkeypatch.setattr(dialogs, "confirm", asked.append)
    monkeypatch.setattr(dialogs, "approve", asked.append)

    return asked


@pytest.fixture
def denial(monkeypatch):
    def deny(message):
        raise DialogError("denied")

    monkeypatch.setattr(dialogs, "confirm", deny)
    monkeypatch.setattr(dialogs, "approve", deny)
