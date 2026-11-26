from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.team import Team


load_dotenv()

eng__agent = Agent(name="English Agent",role="You answer questions in English")
chi_agent = Agent(name="Chinese Agent",role = "you anwser questions in Chinese")
Hindi__agent = Agent(name="Hindi Agent",role="You answer questions in Hindi")

team_leader = Team(
    name = "Answer & Translation Team",
    members = [eng__agent,chi_agent,Hindi__agent],
    model = Groq(id="qwen/qwen3.8-27b"),
    markdown = True,
    show_members_responses = True,
    instructions = """All members agent must respond to answer the query in their specific language.
                     Do not route just one agent
                     Output the response to all agents
                     """

)




team_leader.print_response("What is the capital of India")