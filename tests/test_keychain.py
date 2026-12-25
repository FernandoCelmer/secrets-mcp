import pytest

from secrets_mcp import keychain
from secrets_mcp.errors import VaultError


@pytest.fixture(autouse=True)
def fresh():
    keychain.backend.cache_clear()
    yield
    keychain.backend.cache_clear()


def test_environment_cannot_redirect_the_store(monkeypatch):
    monkeypatch.setenv(
        "PYTHON_KEYRING_BACKEND", "keyring.backends.null.Keyring"
    )

    try:
        module = type(keychain.backend()).__module__
    except VaultError:
        return

    assert module != "keyring.backends.null"


def test_unknown_platform_has_no_store(monkeypatch):
    monkeypatch.setattr(keychain.sys, "platform", "sunos5")

    with pytest.raises(VaultError):
        keychain.backend()
