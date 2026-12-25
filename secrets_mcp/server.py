"""Builds the MCP server and runs it over stdio."""

from importlib.metadata import PackageNotFoundError, version

from mcp.server.fastmcp import FastMCP

from secrets_mcp.tools import execution, secrets

INSTRUCTIONS = """Secrets live in the operating system keychain, grouped by
context. You never receive their values.

Refer to a secret by name and use run_with_secrets to inject it as an
environment variable. Never ask the user to type a secret in chat: call
request_secret instead. Do not try to print, encode, transform or save a
secret. When the user denies a command, stop and report it."""


def build() -> FastMCP:
    mcp = FastMCP("secrets-mcp", instructions=INSTRUCTIONS)
    mcp._mcp_server.version = _version()
    secrets.register(mcp)
    execution.register(mcp)

    return mcp


def _version() -> str:
    try:
        return version("secrets-mcp")
    except PackageNotFoundError:
        return "0.0.0"


def main() -> None:
    build().run()
