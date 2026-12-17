from openai import OpenAI
from dotenv import load_dotenv

import os
# Load environment variables from .env file
load_dotenv()

# Create a client that communicates with Ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" * 40)
print("   My AI Assistant.....")
print("=" * 40)
messages = [
    {
        "role": "system",
        "content": "You are a helful AI teacher. Explain every concepts clearly "
        "and provide examples when necessary with clarity and real-life context."
    }
]

while True:

    user_input = input("\nYou : ")
    # Save the user's message
    messages.append(
        {
            "role" : "user",
            "content" :user_input
        }
    )

    if user_input.lower() == "quit":
        print("\nAI : Goodbye! Have a great day.")
        break
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )

    ai_reply = response.choices[0].message.content

    print("\nAI : " , ai_reply)

    # Save the AI's reply
    messages.append(
        {
            "role" : "user",
            "content" : ai_reply
        },
        {
            "role" : "system",
            "content" : "This is a system message."
        }
    )

    # Lets temporarily add the below - where the conversation memeory is stored in the messages list

    print("\n========== Conversation History ==========")

    for message in messages:
        print(f"{message['role'].title()} : {message['content']}")

    print("==========================================")
    