import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("api_key")
base_url = os.getenv("base_url").rstrip('/')


api_key = os.getenv("tool_model_api_key")
model = os.getenv("tool_model")  # Should be openai/gpt-oss-120b
base_url = os.getenv("tool_model_base_url").rstrip('/')

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# Try to list available models
endpoints = [
    f"{base_url}/v1/models",
    f"{base_url}/models",
]

id_to_find = os.getenv("model")  # Get the model ID to find from environment variable

for endpoint in endpoints:
    print(f"\nTrying: {endpoint}")
    try:
        response = requests.get(endpoint, headers=headers, timeout=10)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("Available models:")
            response_data = response.json()  # Store the JSON response
            
            # Check if response has the expected structure with 'data' field
            if 'data' in response_data:
                # Find the specific model by ID
                model_found = None
                for model in response_data['data']:
                    if model.get('id') == id_to_find:
                        model_found = model
                        break
                
                if model_found:
                    print(f"\n✅ Found model: {id_to_find}")
                    print(f"Model details: {model_found}")
                    # You can access specific fields like:
                    print(f"  - Owned by: {model_found.get('owned_by', 'N/A')}")
                    print(f"  - Created: {model_found.get('created', 'N/A')}")
                else:
                    print(f"\n❌ Model '{id_to_find}' not found in the list")
                    print(f"Available model IDs: {[m.get('id') for m in response_data['data']]}")
            else:
                print("Response doesn't contain 'data' field")
                print(f"Full response: {response_data}")
            
            break
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")