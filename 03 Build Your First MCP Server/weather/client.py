import asyncio
from fastmcp import Client

async def main():
    url = "http://localhost:8000/mcp/"
    async with Client(url) as client:
        if client.is_connected:
            print("Connected to MCP server")

        # List tools
        tools = await client.list_tools()
        print(f"\n--- Available tools ---")
        for tool in tools:
            print(f"{tool.name}: {tool.description}")

        # Call get_weather tool
        result = await client.call_tool("get_weather", {"city": "Surat"})
        print(f"\n--- Tool calls ---")
        print(result)
        print(result.data)

        # Call get_forecast tool
        result = await client.call_tool("get_forecast", {"city": "Surat"})
        print(f"\n--- 3-day Forecast ---")
        print(result)
        print(result.data)

if __name__ == "__main__":
    asyncio.run(main())