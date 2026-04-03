import os
from dotenv import load_dotenv
from openai import OpenAI

# Load your API key from .env file
load_dotenv()

# Initialize the client for OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Make a simple request
response = client.chat.completions.create(
    model="openai/gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Say hello in exactly 5 words"}
    ]
)

print(response.choices[0].message.content)