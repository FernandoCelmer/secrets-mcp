import asyncio

from secrets_mcp import server


def test_exposes_no_tool_that_reads_a_value():
    tools = asyncio.run(server.build().list_tools())

    assert sorted(tool.name for tool in tools) == [
        "list_contexts",
        "list_secrets",
        "request_secret",
        "run_with_secrets",
    ]
