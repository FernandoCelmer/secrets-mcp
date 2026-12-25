from secrets_mcp.config import ALWAYS_LABEL

MESSAGE_VARIABLE = "SECRETS_MCP_MESSAGE"

PREAMBLE = """
[Console]::OutputEncoding = New-Object Text.UTF8Encoding $false
Add-Type -AssemblyName System.Windows.Forms
"""

ASK = (
    PREAMBLE
    + """
$form = New-Object Windows.Forms.Form -Property @{Text='secrets-mcp';Width=440;Height=200;TopMost=$true;StartPosition='CenterScreen'}
$label = New-Object Windows.Forms.Label -Property @{Text=$env:SECRETS_MCP_MESSAGE;Left=12;Top=12;Width=400;Height=60}
$box = New-Object Windows.Forms.TextBox -Property @{Left=12;Top=80;Width=400;UseSystemPasswordChar=$true}
$ok = New-Object Windows.Forms.Button -Property @{Text='Save';Left=332;Top=115;DialogResult='OK'}
$form.Controls.AddRange(@($label,$box,$ok))
$form.AcceptButton = $ok
if ($form.ShowDialog() -ne 'OK') { exit 1 }
[Console]::Out.Write($box.Text)
"""
)

CONFIRM = (
    PREAMBLE
    + """
$owner = New-Object Windows.Forms.Form -Property @{TopMost=$true}
$answer = [Windows.Forms.MessageBox]::Show($owner, $env:SECRETS_MCP_MESSAGE, 'secrets-mcp', 'YesNo', 'Warning', 'Button2')
if ($answer -ne 'Yes') { exit 1 }
"""
)

APPROVE = (
    PREAMBLE
    + f"""
$form = New-Object Windows.Forms.Form -Property @{{Text='secrets-mcp';Width=560;Height=380;TopMost=$true;StartPosition='CenterScreen'}}
$text = $env:SECRETS_MCP_MESSAGE -replace "`n", "`r`n"
$box = New-Object Windows.Forms.TextBox -Property @{{Text=$text;Left=12;Top=12;Width=520;Height=270;Multiline=$true;ReadOnly=$true;ScrollBars='Vertical';TabStop=$false}}
$deny = New-Object Windows.Forms.Button -Property @{{Text='Deny';Left=12;Top=295;Width=100;DialogResult='Cancel'}}
$always = New-Object Windows.Forms.Button -Property @{{Text='{ALWAYS_LABEL}';Left=262;Top=295;Width=160;DialogResult='Yes'}}
$once = New-Object Windows.Forms.Button -Property @{{Text='Allow once';Left=432;Top=295;Width=100;DialogResult='OK'}}
$form.Controls.AddRange(@($box,$deny,$always,$once))
$form.AcceptButton = $deny
$form.CancelButton = $deny
$form.ActiveControl = $deny
$answer = $form.ShowDialog()
if ($answer -eq 'Yes') {{ [Console]::Out.Write('{ALWAYS_LABEL}') }} elseif ($answer -ne 'OK') {{ exit 1 }}
"""
)

Invocation = tuple[list[str], dict[str, str]]


def _powershell(script: str, message: str) -> Invocation:
    command = ["powershell", "-NoProfile", "-STA", "-Command", script]

    return command, {MESSAGE_VARIABLE: message}


def ask(message: str) -> Invocation:
    return _powershell(ASK, message)


def confirm(message: str) -> Invocation:
    return _powershell(CONFIRM, message)


def approve(message: str) -> Invocation:
    return _powershell(APPROVE, message)
