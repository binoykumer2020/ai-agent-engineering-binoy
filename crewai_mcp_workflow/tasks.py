from crewai import Task
from agents import researcher, coder, reviewer

research_task = Task(
    description=("Research the concept of autonomous AI agents. "
    "Explain the key agent loop, tools, state and observations."),

    expected_output = ("A concise technical explanation of autonomous AI agents"),
    agent = researcher
)

coding_task = Task(
    description=("Using the research provided by the AI researcher, create "
    "a simple python example of an autonomous AI agent loop."),

    expected_output = ("A complete Python code example with a short explanation"),
    agent = coder,
    context = [research_task]
)

review_task = Task (
    description= ("Review the generated Python code by the developer."
    "Identify issues, errors and suggest improvements"),

    expected_output = ("A code review containing identified issues,"
    "errors and suggested improvements"),
    agent = reviewer,
    context = [coding_task]
)