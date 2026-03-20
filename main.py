import asyncio
import os
from dotenv import load_dotenv

from mcp import ClientSession, StdioServerParameters

from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent


load_dotenv()

llm = ChatOpenAI()
stdio_server_params = StdioServerParameters(
    command="python", 
    args=["C:/mcp-servers/mcp-crash-course/servers/math_server.py"],
)
# print(os.getenv("OPENAI_API_KEY"))

async def main():
    print("Hello from mcp-crash-course!")


if __name__ == "__main__":
    asyncio.run(main())
