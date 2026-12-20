from dotenv import load_dotenv
from langchain.agents import create_agent
from prompt import SYSTEM_CHEF_PROMPT,CHEF_PROMPT
from langchain.messages import HumanMessage

load_dotenv()

agent = create_agent(model="groq:qwen/qwen3.8-27b",
             system_prompt = SYSTEM_CHEF_PROMPT
             )
response = agent.invoke({
    "messages":[HumanMessage(content="Hello how are you")]
})

print(response["messages"][-1].content)