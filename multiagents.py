from agno.agent import Agent
from agno.team import Team
from agno.models.openai import OpenAIChat
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
import os

load_dotenv()

# API Keys
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

print("GROQ KEY:", os.getenv("GROQ_API_KEY"))
print("OPENAI KEY:", os.getenv("OPENAI_API_KEY"))
# Web Search Agent
web_agent = Agent(
    name="Web Agent",
    role="Search the web for information",
    model=Groq(id="qwen/qwen3-32b"),
    tools=[DuckDuckGoTools()],
    instructions="Always include sources",
    markdown=True,
)

# Finance Agent
finance_agent = Agent(
    name="Finance Agent",
    role="Get financial data",
    model=OpenAIChat(id="gpt-4-0613"),
    tools=[YFinanceTools()],
    instructions="Use tables to display data",
    markdown=True,
)

# Team of agents
agent_team = Team(
    name="Financial Advisory Team",
    mode="coordinate",
    members=[web_agent, finance_agent],
    model=Groq(
        id="qwen/qwen3-32b",
        api_key=os.getenv("GROQ_API_KEY"),
    ),
    instructions=[
        "Always collaborate by cross-referencing news trends with financial metrics."
    ],
    markdown=True,
)

# Run the team
agent_team.print_response(
    "Analyze companies like Tesla, NVDA, Apple and suggest which to buy for long term"
)