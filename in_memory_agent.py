from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

agent  = create_agent(
        model="groq:openai/gpt-oss-20b",
        checkpointer = InMemorySaver() #adding memory to agent
        )

# for agent to remember we also need configuration
config = {"configurable":{"thread_id":"1"}}

response = agent.invoke(
    {"messages":[HumanMessage(content="My favourite color is blue")]},
    config
)
print(response["messages"][-1].content)

response = agent.invoke(
    {"messages":[HumanMessage(content="what is my favourite color")]},
    config
)
print(response["messages"][-1].content)