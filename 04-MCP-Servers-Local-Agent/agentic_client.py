import asyncio
import os
from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient

async def main():
    # Configure MCP server
    config = {
        "mcpServers": {
            "weather":{
                "type":"streamable-http",
                "url":"http://127.0.0.1:8000/mcp"
            }
        }
    }

    client = MCPClient.from_dict(config)
    llm = ChatOllama(base_url="http://localhost:11434",model="qwen3:8b")
    agent = MCPAgent(llm=llm, client=client, max_steps=30)
    result = await agent.run("what's the weather in Quebec and the 3-day forecast?")
    print(f"\nResult: {result}")

if __name__=="__main__":
    asyncio.run(main())