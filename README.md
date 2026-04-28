# MCP Terminal Server

A simple Model Context Protocol (MCP) server that exposes a terminal tool to run shell commands.

## Installation

```bash
cd shellserver
source .venv/bin/activate
pip install mcp
```

## Usage

Run the server:

```bash
python server.py
```

The server uses stdio transport by default, which is the standard way to connect MCP servers to clients like Claude Desktop.

## Tool

### terminal

Run a terminal command and return the output.

**Parameters:**
- `command` (string, required): The terminal command to run.

**Returns:**
A dictionary containing:
- `stdout`: The standard output from the command.
- `stderr`: The standard error from the command.
- `returncode`: The return code of the command.

**Example:**
```python
{
    "stdout": "file1.txt  file2.txt\n",
    "stderr": "",
    "returncode": 0
}
```

## Integration with Claude Desktop

Add the server to Claude Desktop:

```bash
mcp install server.py --name "Terminal Server"
```

Or manually add to your Claude Desktop config:

```json
{
  "mcpServers": {
    "terminal-server": {
      "command": "python",
      "args": ["/path/to/server.py"]
    }
  }
}
```