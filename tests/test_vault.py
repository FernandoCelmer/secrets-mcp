import pytest

from secrets_mcp import index, vault
from secrets_mcp.errors import VaultError


def test_roundtrip_with_long_value(memory):
    vault.set_secret("xpto", "key", "x" * 3500)

    assert vault.get_secret("xpto", "key") == "x" * 3500
    assert index.read() == {"xpto": ["key"]}

    vault.delete_secret("xpto", "key")

    assert index.read() == {}
    assert memory.items == {}


def test_index_holds_no_values(memory, home):
    vault.set_secret("xpto", "key", "do-not-write-me")

    assert "do-not-write-me" not in (home / "index.json").read_text()


@pytest.mark.parametrize("name", ["", "a/b", "a b", "x" * 65])
def test_invalid_name(memory, name):
    with pytest.raises(VaultError):
        vault.set_secret("xpto", name, "value-123")


def test_short_secret_is_stored(memory):
    vault.set_secret("xpto", "key", "1")

    assert vault.get_secret("xpto", "key") == "1"


def test_empty_secret_is_refused(memory):
    with pytest.raises(VaultError):
        vault.set_secret("xpto", "key", "")
