import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

print("CLI started. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye.")
        break

    chat_completion = client.chat.completions.create(
        model = "qwen/qwen3.6-27b",
        messages = [
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    print("\nAssistant: ", chat_completion.choices[0].message.content, "\n")