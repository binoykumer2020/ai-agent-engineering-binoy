from agent import create_research_plan

request = (
    "Research about the job requirements in the AI agent domain"
)

plan = create_research_plan(request)
print("\nRESEARCH PLAN:")
print(plan)
