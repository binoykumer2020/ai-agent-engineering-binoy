from crewai import Agent
from llm import llm 
from mcp_tools import mcp_current_time

researcher = Agent (
    role = "AI Researcher",
    goal = (
        "Research AI agent concept and provide accurate information"
    ),
    backstory = (
        "You are an AI researcher and specialised in the AI agents"
    ),
    llm = llm,
    tools = [mcp_current_time],
    verbose = True
)

coder = Agent (
    role = "Python Developer",
    goal = (
        "Create clear and correct Python code based on research"
    ),
    backstory = (
        "You are an experienced Python developer skilled in creating clear, correct and practical code"
    ),
    llm = llm,
    verbose = True
)

reviewer = Agent (
    role = "Code Reviewer",
    goal = (
        "Review generated code and identify the issues"
    ),
    backstory = (
        "You are an experienced code reviewer skilled in identifying issues "
        "and providing constructive feedback"
    ),
    llm = llm,
    verbose = True
)