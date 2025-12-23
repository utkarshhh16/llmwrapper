import os
from langchain_classic.agents import create_react_agent
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage


GROQ_API_KEY = os.getenv("GROQ_API_KEY")
def get_response_from_ai_agent(model_name: str, query: str, system_prompt: str):
    llm = ChatGroq(model=model_name, api_key=GROQ_API_KEY)

    agent_executor = create_react_agent(llm, tools=[])

    result = agent_executor.invoke({"messages": [HumanMessage(content=query)]})

    return result["messages"][-1].content