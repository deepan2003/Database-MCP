import os
import sys
import asyncio
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from mcp import StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.session import ClientSession
from langchain_mcp_adapters.tools import load_mcp_tools

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-120b")

st.title("🏢 Company Database AI Manager")
st.write("Type a prompt to add data, create tables, or search the database.")

# User input text box
user_input = st.text_input("Your Prompt:")

async def process_prompt(query):
    server_params = StdioServerParameters(command=sys.executable, args=["server.py"])
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            agent = create_react_agent(llm, tools)
            
            # Execute the agent
            response = await agent.ainvoke({"messages": [("user", query)]})
            return response["messages"][-1].content

# When the user clicks the Send button
if st.button("Send") and user_input:
    with st.spinner("Agent is connecting to the database and thinking..."):
        # Streamlit requires asyncio.run to execute async functions
        answer = asyncio.run(process_prompt(user_input))
        st.success("Action Completed!")
        st.write(answer)