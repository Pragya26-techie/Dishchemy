from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from tavily import TavilyClient
from typing import Dict,Any
load_dotenv()

tavily_client = TavilyClient()

@tool
def web_search(query: str) -> Dict[str,Any]:
    """tool for searching the web for information"""
    return tavily_client.search(query)



agent = create_agent(model="groq:openai/gpt-oss-20b",
                    # tools = [] # experiment without using tools
                    tools = [web_search] ) 

                      

response = agent.invoke(
    {"messages":[HumanMessage(content = "give me the latest news of the day")]})

print(response["messages"][-1].content)
print("-------- this is the details-----")
print(response["messages"])
