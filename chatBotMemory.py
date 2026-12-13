from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

conversation: list[types.Content] = []

def chat(user_prompt: str):

    # Add user message
    conversation.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_prompt)]
        )
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=conversation
        )

        reply = response.text
        if reply is None:
            reply = "No response generated."
    except Exception as e:
        conversation.pop()
        return f"Something went wrong: {e}"

    # Add model response
    conversation.append(
        types.Content(
            role="model",
            parts=[types.Part.from_text(text=reply)]
        )
    )
    
    return reply


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    print("Bot:", chat(user_input))