import asyncio
from fastmcp import Client

async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        if client.is_connected:
            print("Connected to Weather MCP Server")
        tools = await client.list_tools()
        print("\n--Available Tools--")
        for t in tools:
            print(f"{t.name}:{t.description}")
        print('\n---Getting Weather for Quebec---')
        response = await client.call_tool("get_weather",{"location":"Quebec City"})
        print("\n--Tool Response get_weather --")
        print(response)
        print(response.data)


if __name__ == "__main__":
    asyncio.run(main())