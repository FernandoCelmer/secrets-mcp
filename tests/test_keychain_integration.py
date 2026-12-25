import sys
import uuid

import pytest

from secrets_mcp import keychain, vault


@pytest.mark.integration
def test_native_backend_per_platform():
    module = type(keychain.backend()).__module__
    expected = [name for name, _ in keychain.BACKENDS[sys.platform]]

    assert module in expected

    if sys.platform == "win32":
        assert keychain.backend().persist == 2


@pytest.mark.integration
def test_real_keychain_roundtrip():
    context = f"ci-{uuid.uuid4().hex[:8]}"
    value = "senha-çãõ-" * 300

    vault.set_secret(context, "dummy", value)

    try:
        assert vault.get_secret(context, "dummy") == value
    finally:
        vault.delete_secret(context, "dummy")

    assert context not in vault.list_contexts()
