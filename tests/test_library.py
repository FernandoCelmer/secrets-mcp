import secrets_mcp


def test_public_api(memory):
    secrets_mcp.set_secret("xpto", "token", "value-123")

    assert secrets_mcp.list_contexts() == ["xpto"]
    assert secrets_mcp.list_secrets("xpto") == ["token"]
    assert secrets_mcp.get_secret("xpto", "token") == "value-123"

    secrets_mcp.delete_secret("xpto", "token")

    assert secrets_mcp.list_contexts() == []
