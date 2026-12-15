import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.tools import Tool
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from typing import List
from pydantic import BaseModel, Field



load_dotenv()
class Sources(BaseModel):
    """ The schema for the sources of the jobs """
    url: str = Field(description="The URL of the source")

class AgentAnswer(BaseModel):
    """ The schema for the answer of the agent """
    answer: str = Field(description="The answer to the question")
    sources: List[Sources] = Field(default_factory=list, description="The sources of the jobs")
    

llm = ChatOllama(model="gemma4:26b")
#llm = ChatOpenAI(model="gpt-5.4")
tools = [TavilySearch()]
agent = create_agent(llm, tools, response_format=AgentAnswer)

def main():
    print("Hello from langchain-course!")

    response = agent.invoke({"messages": [HumanMessage(content="search for 3 jobs in the field of AI in the US san francisco bay area from linkedin")]})
    print(response)


if __name__ == "__main__":
    main()
