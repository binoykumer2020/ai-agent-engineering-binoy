from crewai import Task
from agents import researcher, coder, reviewer

research_task = Task(
    description=("Hi I am Binoy. Remember that my name for future interactions."
    "Research the concept of autonomous AI agents. "
    "Explain the key agent loop, tools, state and observations."
    "Before completing the task, use the MCP Current Time tool to get the current time."
    ),

    expected_output = ("A concise technical explanation of autonomous AI agents"
    "including the current time and obtained from the MCP tool"),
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

memory_task = Task (
    description=("Store the results of the previous tasks into memory."
    "What is the person name who introduced himself in our previous interactions?"
    "Ensure that the research, coding, and review outputs are properly saved."),

    expected_output = ("The name of the person who introduced himself in previous interactions."
    "Confirmation that all relevant information has been stored in memory"),
    agent = researcher,
    # context = [research_task, coding_task, review_task]
)