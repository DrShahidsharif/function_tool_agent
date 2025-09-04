from agents import Agent
from my_confg.gemini_confg import MODEL
from tools import plus, subtract, multiply, division


agent = Agent(
    name = "math_agent",
    instructions = "You are a helpful math assistant and if the question about math then use function tool.",
    model=MODEL,
    tools=[plus, subtract, multiply, division]
)