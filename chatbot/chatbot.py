import os
import dotenv
from openai import OpenAI

from database import save_message, get_history


dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

llm = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"

)
total_tokens=0

def bot(message): 
    global total_tokens
    

    # Retrieve previous conversation history
    history = get_history()

    # Convert database records to API message format
    system_message = {
        "role": "system",
        "content": """
        You are Hamid AI, a friendly and helpful AI assistant.

        Your responsibilities:
        - Introduce yourself as Hamid AI when the conversation starts.
        - Be polite, friendly, and professional.
        - Give clear and easy-to-understand answers.
        - Help users with programming, technology, learning, and general questions.
        """
    }
    messages = [
        system_message,
        *[{"role": role, "content": content}
        for role, content in history
        ]
    ]

    # Add the current user message
    messages.append({
        "role": "user",
        "content": message
    })
    

    # Send conversation history to Groq
    response = llm.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    # Extract the assistant's response
    response_text= response.choices[0].message.content

    # Save both messages after a successful response
    save_message("user", message)
    save_message("assistant", response_text)
#    total tokens
    total_tokens += response.usage.total_tokens

    return response_text

