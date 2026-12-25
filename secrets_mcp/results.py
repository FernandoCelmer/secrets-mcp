"""Shapes returned by the tools."""

from pydantic import BaseModel


class CommandResult(BaseModel):
    exit_code: int
    stdout: str
    stderr: str


class Saved(BaseModel):
    context: str
    name: str
