import asyncio
from fastmcp import Client

async def main():
    url = "http://localhost:8000/mcp/"
    async with Client(url) as client:
        if client.is_connected:
            print("Connected to MCP server")

        #list tools
        tools = await client.list_tools()
        print(f"\n--- Available tools ---")
        for tool in tools:
            print(f"{tool.name}: {tool.description}")

        result = await client.call_tool("add", {"a": 5, "b": 3})
        print(f"\n--- Tool calls ---")
        print(f"Result of add(5, 3): {result}")


        result = await client.call_tool("sub", {"a": 5, "b": 3})
        print(f"Result of sub(5, 3): {result}")

if __name__ == "__main__":
    asyncio.run(main())