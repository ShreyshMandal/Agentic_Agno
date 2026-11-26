from agno.agent import Agent
# from agno.models.openai.responses import OpenAIResponses
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

from agno.tools.duckduckgo import DuckDuckGoTools
# from agno.tools.yfinance import YFinanceTools

load_dotenv()

db = SqliteDb(db_file="agno.db")
db.clear_memories()


def build_agent():
    return Agent(
        db = db,
        model = Groq(id="qwen/qwen3.8-27b"),
        markdown = True,
        add_history_to_context = True,
        # enable_user_memories = True, # removed in update
        enable_agentic_memory=True
    )

agent = build_agent()

user_id= "rahul@gmail.com"

agent.print_response("I am rahul & I am data analyst.",user_id = user_id)
agent.print_response("Who am I",user_id=user_id)

memories = agent.get_user_memories(user_id=user_id)

print("memories:")
pprint(memories)