from dotenv import load_dotenv
import os

from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()

llm = ChatNVIDIA(
    # model=os.getenv("nvidia/nemotron-nano-12b-v2-vl:free")
    model= os.getenv("nemotron_ultra_model"),
    api_key=os.getenv("nemotron_ultra_api_key"),
    timeout=200
)
from langchain_core.tools import tool
import inspect

print(inspect.signature(ChatNVIDIA.bind_tools))
@tool
def hello_tool(name: str) -> str:
    """Return hello."""
    return f"Hello {name}"
print("Sending...")
# llm = llm.bind_tools([hello_tool])

response = llm.invoke("Say hello.")
print(response)