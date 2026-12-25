"""Tool that uses secrets."""

from functools import partial

from anyio import to_thread
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

from secrets_mcp import runner
from secrets_mcp.config import DEFAULT_TIMEOUT
from secrets_mcp.results import CommandResult


def register(mcp: FastMCP) -> None:
    @mcp.tool(
        annotations=ToolAnnotations(destructiveHint=True, openWorldHint=True)
    )
    async def run_with_secrets(
        context: str,
        command: list[str],
        env: dict[str, str],
        cwd: str | None = None,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> CommandResult:
        """Run a command with secrets as environment variables.

        command is an argument list, run without a shell. env maps a
        variable name to a secret name, for example
        {"GITHUB_TOKEN": "github_token"}. The user approves the command in
        a native dialog unless a saved rule allows it. Output is redacted.
        """
        return await to_thread.run_sync(
            partial(runner.run, context, command, env, cwd, timeout)
        )
