from datetime import date
import os
from langchain_groq import ChatGroq
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool
from memory import get_session_history
from rag import get_retriever
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('Grok_Api_key')

search_tool = DuckDuckGoSearchRun(
    name="web_search",
    description=(
        "Search the web for current information. Use when the question is not in the document."
    ),
)

@tool
def get_current_date() -> str:
    """Returns today's date. Use when user asks about current date or time."""
    return str(date.today())


chat = ChatGroq(
    model = 'llama-3.1-8b-instant',
    temperature = 0.0,
    api_key = api_key
)

tools = [search_tool, get_current_date]

prompt = ChatPromptTemplate.from_messages([
    ('system',"You are a helpful study assistant. Use the document context to answer questions. "
        "If not found in document, use web search."),
    MessagesPlaceholder(variable_name='history'), 
    ('human','{input}'),
    MessagesPlaceholder(variable_name='agent_scratchpad')
])

agent = create_tool_calling_agent(chat, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=5,          
    handle_parsing_errors=True   
)

def get_response(question: str, session_id: str) -> str:
    agent_with_memory = RunnableWithMessageHistory(
        agent_executor,
        get_session_history,        
        input_messages_key="input",
        history_messages_key="history" 
        )
    
    config = {"configurable": {"session_id": session_id}}
    response = agent_with_memory.invoke({"input": question}, config=config)
    return response["output"]