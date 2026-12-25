"""The names of the stored secrets. Values never reach this file."""

import json

from secrets_mcp.config import data_dir
from secrets_mcp.reference import Reference


def read() -> dict[str, list[str]]:
    path = data_dir() / "index.json"

    if not path.exists():
        return {}

    content: dict[str, list[str]] = json.loads(
        path.read_text(encoding="utf-8")
    )

    return content


def _save(content: dict[str, list[str]]) -> None:
    folder = data_dir()
    folder.mkdir(parents=True, exist_ok=True)
    draft = folder / "index.json.tmp"
    draft.write_text(json.dumps(content, indent=2), encoding="utf-8")
    draft.replace(folder / "index.json")


def add(reference: Reference) -> None:
    content = read()
    names = {*content.get(reference.context, []), reference.name}
    content[reference.context] = sorted(names)
    _save(content)


def remove(reference: Reference) -> None:
    content = read()
    names = [
        name
        for name in content.get(reference.context, [])
        if name != reference.name
    ]

    if names:
        content[reference.context] = names
    else:
        content.pop(reference.context, None)

    _save(content)
