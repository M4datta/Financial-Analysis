import os
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools

# 1. Generate a FRESH key to replace the leaked one
NEW_SAFE_GROQ_KEY = "NEW_SAFE_GROQ_KEY"

agent = Agent(
    model=Groq(
        id="qwen/qwen3-32b",
        api_key=NEW_SAFE_GROQ_KEY
    ), 
    description="You are an assistant please reply based on the question",
    tools=[DuckDuckGoTools()],
    markdown=True
)

agent.print_response("Who won the India vs New Zealand finals in Champions Trophy 2025?")
