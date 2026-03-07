import asyncio
from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient


async def main():
    """Run the example using a configuration file."""

    config = {
        "mcpServers": {
            "weather_server": {
                "command" : "uv",
                "args": [
                    "run",
                    "--directory", 
                    "D:\\MCP - MASTERY - COURSE\\ML 02\\04 MCP Servers and Local Agent",
                    "weather_server.py"]
            }
        }
    }

    # Create MCPClient from config file
    client = MCPClient.from_dict(config)

    # Create LLM
    llm = ChatOllama(base_url="http://localhost:11434",model="qwen3:8b")

    # Create agent with the client
    agent = MCPAgent(llm=llm, client=client, max_steps=30, pretty_print=True)

    # Run the query
    result = await agent.run(
        "Find out the current weather in New York and the 3-day forecast, then summarize it.",
        max_steps=30,
    )
    print(f"\nResult: {result}")


if __name__ == "__main__":
    # Run the appropriate example
    asyncio.run(main())