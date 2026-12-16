from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tavily = TavilyClient()

# @tool
# def search(query) -> str:
    # """
    # Tool to search over the internet
    # Args:
    #     query: query to search for 
    # Returns:
    #     The search result
    # """
    # print(query)
    # return tavily.search(query)


llm = ChatOpenAI(model="gpt-6.1-terra")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello!")
    result = agent.invoke({"messages": [HumanMessage(content="what is the weether in tanta?")]})
   
    print(result)


if __name__ == "__main__":
    main()
