Invocation = tuple[list[str], dict[str, str]]


def ask(message: str) -> Invocation:
    command = [
        "zenity",
        "--entry",
        "--hide-text",
        "--title=secrets-mcp",
        f"--text={message}",
    ]

    return command, {}


def confirm(message: str) -> Invocation:
    command = [
        "zenity",
        "--question",
        "--no-markup",
        "--default-cancel",
        "--title=secrets-mcp",
        "--ok-label=Allow once",
        "--cancel-label=Deny",
        f"--text={message}",
    ]

    return command, {}
