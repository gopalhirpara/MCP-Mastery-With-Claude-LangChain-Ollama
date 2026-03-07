import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    url = "http://localhost:8000/mcp/"
    async with streamablehttp_client(url) as (read, write, get_session_id):
        async with ClientSession(read, write) as session:
            print(f"before initialization, Session ID: {get_session_id()}")
            await session.initialize()
            print(f"after initialization, Session ID: {get_session_id()}")

            result = await session.call_tool("add", {"a": 5, "b": 3})
            print(f"Result of add(5, 3): {result}")

            result = await session.call_tool("sub", {"a": 5, "b": 3})
            print(f"Result of sub(5, 3): {result}")

if __name__ == "__main__":
    asyncio.run(main())