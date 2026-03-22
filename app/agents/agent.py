# from langchain.agents import create_react_agent, AgentExecutor
# # from app.services.llm_service import get_llm
# from app.services.llm_service import get_llm
# from app.tools.news_search import news_search
# from langchain_core.prompts import ChatPromptTemplate
# #Initializing the agent with the language model and tools to be used in the application

# prompt=ChatPromptTemplate.from_messages([
#     ("system", "You are a helpful assistant that provides the latest news based on user queries."),
#     ("human", "{input}"),
#     ("placeholder", "{agent_scratchpad}")
# ])

# def get_agent():
#     llm = get_llm()
#     tools = [news_search]
#     prompt = ChatPromptTemplate.from_messages([
#         ("system", "You are a news assistant. Always fetch latest data using tools."),
#         ("human", "{input}"),
#         ("placeholder", "{agent_scratchpad}")
#     ])

#     agent=create_react_agent(llm=llm, 
#                               tools=tools, 
#                               prompt=prompt)
    
#     return AgentExecutor(agent=agent, tools=tools, verbose=True)
    












from langchain.agents import create_react_agent, AgentExecutor
from app.services.llm_service import get_llm
from app.tools.news_search import news_search
from langchain_core.prompts import ChatPromptTemplate

def get_agent():
    llm = get_llm()
    tools = [news_search]

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful AI news assistant.

You have access to the following tools:
{tools}

Use the following format:

Question: the input question
Thought: think about what to do
Action: one of {tool_names}
Action Input: input to the action
Observation: result
... repeat if needed ...
Final Answer: answer to the user
"""),
        ("human", "{input}"),
        ("ai", "{agent_scratchpad}")
    ])

    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    return AgentExecutor(agent=agent, tools=tools, verbose=True)