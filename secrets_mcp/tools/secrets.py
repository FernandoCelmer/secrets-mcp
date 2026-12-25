"""Tools that list and capture secrets."""

from anyio import to_thread
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from secrets_mcp import dialogs, vault
from secrets_mcp.reference import Reference
from secrets_mcp.results import Saved


def register(mcp: FastMCP) -> None:
    read_only = ToolAnnotations(readOnlyHint=True, openWorldHint=False)

    @mcp.tool(annotations=read_only)
    def list_contexts() -> list[str]:
        """List contexts that hold secrets."""
        return vault.list_contexts()

    @mcp.tool(annotations=read_only)
    def list_secrets(context: str) -> list[str]:
        """List secret names in a context. Values are never returned."""
        return vault.list_secrets(context)

    @mcp.tool(
        annotations=ToolAnnotations(destructiveHint=True, openWorldHint=False)
    )
    async def request_secret(context: str, name: str) -> Saved:
        """Open a native dialog so the user types a secret.

        Use it when a secret is missing or has to be replaced. The value
        is never returned.
        """
        reference = Reference(context, name)
        action = "Replace" if vault.exists(context, name) else "Enter"
        value = await to_thread.run_sync(
            dialogs.ask_secret, f"{action} the secret {reference}"
        )
        vault.set_secret(context, name, value)

        return Saved(context=context, name=name)
