import asyncio
import os
from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient


async def main():
    # Configure MCP server

    client = MCPClient.from_config_file(os.path.join(os.path.dirname(__file__),"mcp.json"))
    llm = ChatOllama(base_url="http://localhost:11434", model="gpt-oss")  #model="qwen3:8b") #deepseek-r1
    agent = MCPAgent(llm=llm, client=client, max_steps=30,use_server_manager=True) #use_server_manager=True means dinamically choosing the server
    result = await agent.run("what's the weather in Quebec and the 3-day forecast? Also, what's 12 multiplied by 12")
    print(f"\nResult: {result}")

if __name__=="__main__":
    asyncio.run(main())