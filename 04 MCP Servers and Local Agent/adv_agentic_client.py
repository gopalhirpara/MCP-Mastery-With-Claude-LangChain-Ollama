import asyncio
from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient
import os


async def main():
    """Run the example using a configuration file."""
    # Create MCPClient from config file
    client = MCPClient.from_config_file(os.path.join(os.path.dirname(__file__), "mcp-http.json"))

    # Create LLM
    llm = ChatOllama(base_url="http://localhost:11434",model="qwen3:8b")

    # Create agent with the client
    agent = MCPAgent(llm=llm, client=client, max_steps=30, pretty_print=True)

    # Run the query
    result = await agent.run(
        "Find out the current weather in New York and the 3-day forecast, then summarize it. and 6 + 6 and 12 - 6 ans?",
        max_steps=30,
    )
    print(f"\nResult: {result}")


if __name__ == "__main__":
    # Run the appropriate example
    asyncio.run(main())