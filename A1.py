import requests
import os
from dotenv import load_dotenv
from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, BaseMessage, AIMessage

load_dotenv()

class AgentState(TypedDict):
    messages: List[BaseMessage]

api_key = os.getenv("api_key")
model = os.getenv("model")  # Should be openai/gpt-oss-120b
base_url = os.getenv("base_url").rstrip('/')

def call_nim_api(messages):
    """Direct API call to NVIDIA NIM"""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    formatted_messages = []
    for msg in messages:
        if isinstance(msg, HumanMessage):
            formatted_messages.append({"role": "user", "content": msg.content})
        elif isinstance(msg, AIMessage):
            formatted_messages.append({"role": "assistant", "content": msg.content})
    
    data = {
        "model": model,
        "messages": formatted_messages,
        "temperature": 0.7,
        "max_tokens": 1024
    }
    
    endpoint = f"{base_url}/v1/chat/completions"
    
    try:
        response = requests.post(
            endpoint,
            headers=headers,
            json=data,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            raise Exception(f"API Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ API call failed: {e}")
        raise

def process(state: AgentState) -> AgentState:
    try:
        response_content = call_nim_api(state['messages'])
        ai_message = AIMessage(content=response_content)
        print(f"🤖 AI: {response_content}")
        state["messages"].append(ai_message)
    except Exception as e:
        print(f"❌ Error: {e}")
        fallback = AIMessage(content="I'm having trouble connecting. Please try again later.")
        state["messages"].append(fallback)
    
    return state

graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

agent = graph.compile()

print("🤖 Chat started! Type 'exit' to quit.")
print(f"📝 Model: {model}")
print("-" * 50)

while True:
    user_input = input('\n👤 You: ')
    if user_input.lower() == "exit":
        break
    
    try:
        agent.invoke({"messages": [HumanMessage(content=user_input)]})
    except Exception as e:
        print(f"❌ Execution error: {e}")