from ollama import chat
from tools import search_web, read_webpage

MODEL = "qwen3:1.7b"
AVAILABLE_TOOLS = {
        "search_web" : search_web, 
        "read_webpage" : read_webpage
        }

TOOLS = [
    search_web,
    read_webpage
]

def research_agent(user_request):

    messages = [
        {
            "role": "user",
            "content": user_request
        }
    ]

    while True:
        response = chat(
            model=MODEL, 
            messages=messages,
            tools=TOOLS
            )
        messages.append(response.message)

        if not response.message.tool_calls:
            print("\nNo tool calls made, returning final answer.")
            return response.message.content
        for tool_call in (response.message.tool_calls):
            tool_name = (tool_call.function.name)
            arguments = (tool_call.function.arguments)

            print(f"\nCalling tool: {tool_name}")
            print(f"Arguments: {arguments}")

            tool_function = (AVAILABLE_TOOLS.get(tool_name))

            if tool_function is None:
                result = (f"Unknown tool: "
                          f"{tool_name}")
            else:
                result = tool_function(**arguments)

            messages.append({
                "role": "tool",
                "content": str(result),
                "tool_name": tool_name
            })

# Create a research plan - but separating a plan is a good practice
# Planner -> Reserach Plan -> Reserach agent - we can create another file 
# only reason is adding a one and simple function

def create_research_plan ( user_request):
    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": ("You are a research assistant. "
                "Create a research plan for the following user request: " 
                " Create a concise and ordered research plan for the user's research and "
                "return only the numbered steps")
            }, 

            {
                "role": "user",
                "content": user_request
            }
        ]
    )
    return response.message.content


        