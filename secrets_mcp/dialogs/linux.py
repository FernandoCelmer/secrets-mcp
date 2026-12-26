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
