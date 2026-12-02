import asyncio
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py"))])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["summarize_sample"]
            result = await session.call_tool("summarize_sample", {})
            assert not result.isError and result.structuredContent == {
                "columns": ["sku", "stock", "category"], "rows": 2, "blank_cells": 1}
            print("MCP discovery and tool invocation passed")


asyncio.run(main())
