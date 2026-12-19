from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.messages import HumanMessage

load_dotenv()

# temperature -> 0 to 1 from least creative to most creative
model = ChatGroq(model="openai/gpt-oss-20b",
                 temperature = 1.0)
# response = model.invoke("what is the capital of italy tell me more about it")
# print(response.content)

# create agent
agent = create_agent(model=model)

# response streaming
for token,metadata in agent.stream(
   {
        "messages":[HumanMessage(content = "What is the best company for fresher to join as aienginner/ml engineer role")]
    },
    stream_mode = "messages"
):
    if token.content:
        print(token.content,end = "",flush = True)

"""

response = agent.invoke(
    {
        "messages":[HumanMessage(content = "What is the best company for fresher to join as aienginner/ml engineer role")]
    }
)
print(response["messages"][-1].content)
"""