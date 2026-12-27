"""Starts the real server and talks to it, as an AI assistant would."""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = Path(__file__).resolve().parent.parent / "server.py"


async def list_and_call():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            answer = await session.call_tool("get_employee_leave_balance", {"emp_id": "E003"})
            return tools.tools, answer


def test_server_starts_and_answers():
    tools, answer = asyncio.run(asyncio.wait_for(list_and_call(), timeout=60))
    assert len(tools) == 18
    assert not answer.isError
    assert "Vacation" in answer.content[0].text
