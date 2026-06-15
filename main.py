
from fastmcp import FastMCP
import random
import json

# create fastmcp server instance
mcp = FastMCP("Simple calculator server")

# tool: add two numbers
@mcp.tool("add")
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def random_number(start: int, end: int) -> int:
    """Generate a random number between start and end."""
    return random.randint(start, end)


# resource: server information
@mcp.resource("info://server")
def server_info() -> str:
    """Return server information."""
    return json.dumps({
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A simple server that provides basic calculator functions.",
        "tools": ["add", "random_number"],
        "authors": ["chaitanya"],
    })

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
