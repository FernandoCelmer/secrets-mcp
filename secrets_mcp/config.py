"""Constants and file locations."""

import os
import sys
from pathlib import Path

SERVICE = "secrets-mcp"
HOME_VARIABLE = "SECRETS_MCP_HOME"
DIALOG_TIMEOUT = 120
DIALOG_LIMIT = 2000
ALWAYS_LABEL = "Always in this folder"
OUTPUT_LIMIT = 20000
DEFAULT_TIMEOUT = 60
MAX_TIMEOUT = 600
CHUNK_SIZE = 1000


def data_dir() -> Path:
    override = os.environ.get(HOME_VARIABLE)

    if override:
        return Path(override)

    if sys.platform == "win32":
        return Path(os.environ["APPDATA"]) / SERVICE

    return Path.home() / ".config" / SERVICE
