"""Simple MCP Server that exposes a terminal tool to run shell commands."""

from mcp.server.fastmcp import FastMCP
import subprocess
import asyncio
from pathlib import Path
from typing import Any, Dict

# Create an instance of the FastMCP server
mcp = FastMCP("Terminal Server")

# Path to the README file on Desktop
README_PATH = Path.home() / "Desktop" / "mcppythonsdkreadme.md"


@mcp.resource("file://mcppythonsdkreadme")
async def mcppythonsdkreadme() -> str:
    """Read the MCP Python SDK mcppythonsdkreadme.md from Desktop.

    Returns:
        The contents of the mcppythonsdkreadme.md file.
    """
    desktop_path = Path.home() / "Desktop"
    README_PATH = desktop_path / "mcppythonsdkreadme.md"

    try:
        with open(README_PATH, "r") as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: File not found at {README_PATH}"
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool()
async def terminal(command: str) -> Dict[str, Any]:
    """Run a terminal command and return the output.

    Args:
        command: The command to execute in the terminal

    Returns:
        A dictionary containing:
            - stdout: The standard output from the command.
            - stderr: The standard error from the command.
            - returncode: The return code of the command.
    """
    try:
        # Execute the command using asyncio to avoid blocking the server
        result = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        # Get the output and error streams
        stdout, stderr = await result.communicate()

        # Return the results as a dictionary
        return {
            "stdout": stdout.decode() if stdout else "",
            "stderr": stderr.decode() if stderr else "",
            "returncode": result.returncode,
        }
    except Exception as e:
        return {
            "stdout": "",
            "stderr": str(e),
            "returncode": -1,
        }


if __name__ == "__main__":
    mcp.run("stdio")