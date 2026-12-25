ASK = """on run argv
activate
set answer to display dialog (item 1 of argv) with title "secrets-mcp" default answer "" with hidden answer
return text returned of answer
end run"""

CONFIRM = """on run argv
activate
display dialog (item 1 of argv) with title "secrets-mcp" buttons {"Deny", "Allow once"} default button "Deny" cancel button "Deny" with icon caution
return "yes"
end run"""

Invocation = tuple[list[str], dict[str, str]]


def ask(message: str) -> Invocation:
    return ["/usr/bin/osascript", "-e", ASK, message], {}


def confirm(message: str) -> Invocation:
    return ["/usr/bin/osascript", "-e", CONFIRM, message], {}
