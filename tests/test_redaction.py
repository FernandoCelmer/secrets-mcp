import base64
from urllib.parse import quote

import pytest

from secrets_mcp.redaction import MASK, redact

SECRET = "s3cr3t-Value/+ 42"


@pytest.mark.parametrize(
    "leak",
    [SECRET, SECRET.encode().hex(), quote(SECRET, safe="")],
)
def test_redacts_encodings(leak):
    assert redact(f"<{leak}>", [SECRET]) == f"<{MASK}>"


@pytest.mark.parametrize("prefix", ["", "a", "ab", "user:"])
def test_redacts_base64_at_any_offset(prefix):
    encoded = base64.b64encode(f"{prefix}{SECRET}".encode()).decode()

    assert MASK in redact(encoded, [SECRET])


def test_redacts_each_line_of_a_multiline_secret():
    assert redact("line-two", ["line-one\nline-two"]) == MASK


def test_short_secret_is_masked_only_when_alone():
    assert redact("pin=42, port 4242", ["42"]) == f"pin={MASK}, port 4242"


def test_text_without_secrets_is_untouched():
    assert redact("hello", []) == "hello"
