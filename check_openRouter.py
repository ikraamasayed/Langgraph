import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

# Initialize the client with OpenRouter's base URL and your API key
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("open_router"),
    timeout=200
)

# Test the connection by sending a chat message
response = client.chat.completions.create(
    model="nvidia/nemotron-nano-12b-v2-vl:free",  # Or use a specific model, e.g., "deepseek/deepseek-r1" or "openai/gpt-4o"
    messages=[
        {
            "role": "user",
            "content": "what is the GPU ",
        }
    ],
)

print(response.choices[0].message.content)

print(response.choices)