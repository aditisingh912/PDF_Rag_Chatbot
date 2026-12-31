import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_llm():
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not found in .env")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    return client
client = get_llm()

response = client.chat.completions.create(
    model="openrouter/free",  # Auto-selects an available free model
    # Or pick a specific one, e.g.: "meta-llama/llama-3.3-70b-instruct:free"
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(response.choices[0].message.content)