import os
import sys
import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from mcp import StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.session import ClientSession
from langchain_mcp_adapters.tools import load_mcp_tools

load_dotenv()

# 1. Set your Groq API Key & Model
llm = ChatGroq(model="openai/gpt-oss-120b")

async def run_agent():
    # 2. Tell the client how to start your server.py
    # (If using conda, you might need the full path to your conda python.exe)
    server_params = StdioServerParameters(
        command=sys.executable, 
        args=["server.py"]
    )
    
    # 3. Connect to the MCP server securely
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()
            
            # 4. THE BRIDGE: This automatically reads server.py and loads your tools!
            tools = await load_mcp_tools(session)
            
            # 5. Build the LangGraph agent using your REAL database tools
            agent = create_react_agent(llm, tools)
            
            # 6. Test it with a query
            user_input = "Please set up the database, then add an IT department."
            
            print("Agent is thinking and executing tools...\n")
            response = await agent.ainvoke({"messages": [("user", user_input)]})
            
            print("Final Answer:")
            print(response["messages"][-1].content)

if __name__ == "__main__":
    # We use asyncio because MCP client connections run asynchronously
    asyncio.run(run_agent())