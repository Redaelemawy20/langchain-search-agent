from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

@tool
def check_weather_in_egypt(city) -> str:
    """
    Tool to query weather in egypt
    Args:
        city: city to search for 
    Returns:
        The search result
    """
    print("search cities.. ", city)
    return "warm"


llm = ChatOpenAI(model="gpt-6.1-terra")
tools = [check_weather_in_egypt]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello!")
    result = agent.invoke({"messages": [HumanMessage(content="what is the weether in tanta?")]})
   
    print(result)


if __name__ == "__main__":
    main()
