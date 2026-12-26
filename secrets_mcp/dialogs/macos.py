ASK = """on run argv
activate
set answer to display dialog (item 1 of argv) with title "secrets-mcp" default answer "" with hidden answer
return text returned of answer
end run"""

Invocation = tuple[list[str], dict[str, str]]


def ask(message: str) -> Invocation:
    return ["/usr/bin/osascript", "-e", ASK, message], {}
