"""The address of a secret: a context and a name."""

import re
from dataclasses import dataclass

from secrets_mcp.errors import VaultError

NAME = re.compile(r"[A-Za-z0-9_.-]{1,64}")


@dataclass(frozen=True)
class Reference:
    context: str
    name: str

    def __post_init__(self) -> None:
        for part in (self.context, self.name):
            if not NAME.fullmatch(part):
                raise VaultError(
                    f"invalid name: {part!r} (use letters, digits, _ . -)"
                )

    def key(self, kind: str) -> str:
        return f"{self.context}/{self.name}/{kind}"

    def __str__(self) -> str:
        return f"{self.context}/{self.name}"
