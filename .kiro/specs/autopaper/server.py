from mcp.server import Server
from mcp.types import Tool
import mcp.server.stdio
import asyncio

# Create MCP server
server = Server("my-python-mcp")

# Example tool
@server.tool()
async def add_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b


async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream)


if __name__ == "__main__":
    asyncio.run(main())
