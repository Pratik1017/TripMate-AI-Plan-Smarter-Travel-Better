from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

client = MultiServerMCPClient(
    {
        "tavily": {
            "transport": "http",
            "url": f"https://mcp.tavily.com/mcp/?tavilyApiKey={api_key}"
        }
    }
)

async def main():

    tools = await client.get_tools()

    print(tools)

    for tool in tools:
        tool_selected = next(
            tool
            for tool in tools
            if tool.name == "tavily_search"
        )

        result = await tool_selected.ainvoke({"query": "I am planning a trip of dubai"})
        print(result)

if __name__ == "__main__":
    asyncio.run(main())