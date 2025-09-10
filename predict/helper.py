# Import necessary tools
import os
from dotenv import load_dotenv
load_dotenv()

from langchain.chains.llm import LLMChain
from langchain.chains.llm_math.base import LLMMathChain
from langchain_community.utilities import WikipediaAPIWrapper 
from langchain.agents import AgentType, initialize_agent
from langchain.tools import Tool 
from langchain.tools.tavily_search import TavilySearchResults 
from langchain_groq import ChatGroq
from predict.prompt import custom_prompt

# load env variable
groq_api_key = os.getenv("GROQ_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

# setup llm
llm = ChatGroq(model='gemma2-9b-it', api_key=groq_api_key)


def create_assistant_agent(question):
    # initialize wikipedia the tools
    wikipedia_wrapper = WikipediaAPIWrapper()
    wikipedia_tool = Tool(
        name="wikipedia",
        func=wikipedia_wrapper.run,
        description="A tool for retrieving information from Wikipedia about a given topic."
    )

    # initialize the math toos
    llm_math_chain = LLMMathChain.from_llm(llm=llm)
    math_tool = Tool(
        name="llm-math",
        func=llm_math_chain.run,
        description="An LLM-powered tool for solving mathematical problems, capable of handling complex calculations."
    ) 

    # Initialize the web search tools
    web_search = TavilySearchResults(tavily_api_key=tavily_api_key)
    web_search_tools = Tool(
        name="web-search",
        func=web_search.run,
        description="A tool for searching the internet for recent or specific information about a given topic."
    ) 

    # LLM chain
    chain = LLMChain(llm=llm, prompt=custom_prompt)

    # Initialize reasoning tools
    reasoning_tool = Tool(
        name="reasoning-tool",
        func=chain.run,
        description="A tool for answering logic-based and reasoning questions."
    )

    # Combine all tolls
    tools = [wikipedia_tool, math_tool, web_search_tools, reasoning_tool]

    # Initialize agent
    assistant_agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=False,
        handle_parsing_errors=True 
    )

    return assistant_agent.invoke({"input": question})

