"""Removes secrets and their common encodings from text."""

import base64
import json
import re
from urllib.parse import quote, quote_plus

MASK = "[REDACTED]"
MIN_FRAGMENT = 4


def _base64_variants(raw: bytes) -> set[str]:
    found: set[str] = set()

    for encode in (base64.b64encode, base64.urlsafe_b64encode):
        found.add(encode(raw).decode().rstrip("="))

        for offset in range(3):
            encoded = encode(b"\0" * offset + raw).decode().rstrip("=")
            start = (offset * 8 + 5) // 6
            end = (offset + len(raw)) * 8 // 6
            found.add(encoded[start:end])

    return found


def variants(secret: str) -> set[str]:
    found: set[str] = set()

    for piece in {secret, *secret.splitlines()}:
        if len(piece) < MIN_FRAGMENT:
            continue

        raw = piece.encode()
        found |= {
            piece,
            raw.hex(),
            raw.hex().upper(),
            quote(piece, safe=""),
            quote_plus(piece),
            json.dumps(piece)[1:-1],
        }
        found |= _base64_variants(raw)

    return {item for item in found if len(item) >= MIN_FRAGMENT}


def redact(text: str, secrets: list[str]) -> str:
    needles: set[str] = set()

    for secret in secrets:
        needles |= variants(secret)

    for needle in sorted(needles, key=len, reverse=True):
        text = text.replace(needle, MASK)

    for secret in secrets:
        if 0 < len(secret) < MIN_FRAGMENT:
            alone = rf"(?<![A-Za-z0-9]){re.escape(secret)}(?![A-Za-z0-9])"
            text = re.sub(alone, MASK, text)

    return text
