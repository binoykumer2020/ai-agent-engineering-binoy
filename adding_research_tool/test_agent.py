from agent import research_agent

request = """
Test request for the research agent. Search the web for the latest
AI jobs. Domian and explain the five most important skill requirements
"""

answer = research_agent(request)

print("\nFINAL ANSWER")
print(answer)