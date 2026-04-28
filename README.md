# MCP Terminal Server

A Model Context Protocol (MCP) server that exposes a terminal tool to run shell commands and provides a resource to read files from your Desktop.

## Features

- **Terminal Tool**: Execute shell commands and get structured output (stdout, stderr, returncode)
- **File Resource**: Read `mcppythonsdkreadme.md` from your Desktop
- **Async Implementation**: Non-blocking command execution using asyncio

## Installation

### Using uv (Recommended)

```bash
cd shellserver
uv sync
```

### Using pip

```bash
cd shellserver
source .venv/bin/activate
pip install mcp
```

## Usage

### Run the server

```bash
uv run server.py
```

Or with pip:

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

## Resources

### file://mcppythonsdkreadme

Reads the contents of `mcppythonsdkreadme.md` from your Desktop.

**Returns:**
- The full text content of the file, or an error message if not found.

## Docker

You can also run the server in a Docker container:

```bash
docker build -t shellserver-app .
docker run --rm -it shellserver-app
```

## Integration with Claude Desktop

Add the server to Claude Desktop:

```bash
mcp install server.py --name "Terminal Server"
```

Or manually add to your Claude Desktop config:

```json
To Run from Docker

"mcpServers": {
    "shell": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "--init",
        "-e",
        "DOCKER_CONTAINER=true",
        "shellserver-app"
      ]
    }
  }

  To Run from local 

  "mcpServers": {
    "shell": {
      "command": "/.local/bin/uv",
      "args": [
        "--directory",
        "/mcpServers/shellserver",
        "run",
        "server.py"
      ]
    }
  }
```