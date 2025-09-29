from langchain_core.tools import tool
import subprocess, os, pathlib

@tool
def disk_usage(path: str = ".") -> str:
    """Return human-readable disk size of a folder (du -sh)."""
    return subprocess.check_output(["du", "-sh", path], text=True)
@tool
def echo(text: str) -> str:
    """Echo back the user’s text."""
    return text
from langchain_core.tools import tool
import subprocess, os, pathlib

@tool
def disk_usage(path: str = ".") -> str:
    """Return human-readable disk size of a folder (du -sh)."""
    return subprocess.check_output(["du", "-sh", path], text=True)
