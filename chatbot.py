import os
from dotenv import load_dotenv
from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage

load_dotenv()

api_key = os.getenv("MISTRAL_API_KEY")
client = MistralClient(api_key=api_key)

print("🤖 Chatbot started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Bye 👋")
        break

    response = client.chat(
        model="mistral-small",
        messages=[
            ChatMessage(role="user", content=user_input)
        ]
    )

    print("Chatbot:", response.choices[0].message.content)