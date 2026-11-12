AGENT 3 : ReAct Agent 
    - learn how to create tools in LangGraph
    - how to create ReAct Graph 
    - work with different Types of Messages Such as ToolMessages
    - test out robustness of Graph
    GOAL : Create Robust ReAct Agent !!
# LangGraph Agent Experiments

A collection of Python projects exploring **LangGraph, LangChain, LLM agents, tool calling, conversational state management, and Retrieval-Augmented Generation (RAG)**.

This repository documents my practical exploration of building graph-based AI workflows, from basic LLM interactions to tool-using agents and document retrieval systems.

## Technologies

- **Python 3.14** – Programming language
- **LangGraph** – Agent workflow orchestration and state management
- **LangChain** – LLM integrations, tools, and document processing
- **NVIDIA AI Endpoints** – LLM and embedding integrations
- **OpenRouter** – LLM API integration
- **Ollama** – Local LLM experimentation
- **ChromaDB** – Vector storage and similarity search
- **PyPDF** – PDF document loading
- **Pydantic** – Data validation
- **python-dotenv** – Environment configuration

## Experiments and Projects

### 1. Basic LLM Agent
Files: `Agent1.py`

- Build a basic LangGraph state machine.
- Connect an LLM to a graph node.
- Process user messages and generate responses.
- Explore graph states, nodes, and edges.

### 2. Conversational Memory
Files: `Agent2.py`, `Agent2_1.py`

- Maintain conversation history during execution.
- Pass previous messages to the LLM.
- Store conversation logs in text files.
- Explore state management across multiple interactions.

### 3. ReAct Tool-Calling Agent
File: `ReAct.py`

- Implement mathematical tools for addition, subtraction, and multiplication.
- Bind tools to an LLM.
- Execute tool calls through LangGraph's ToolNode.
- Route execution based on LLM tool-call decisions.
- Return a final response after tool execution.

### 4. AI Document Drafting Agent
Files: `Drafter2.py`, `drafter.py`

- Define document update and save tools.
- Use an LLM to modify document content.
- Orchestrate tool execution through LangGraph.
- Save generated documents as text files.

### 5. Stock Market PDF RAG Agent
File: `MY_RETRIEVER.py`

Document: `Stock_Market_Performance_2024.pdf`

- Load and process PDF documents using PyPDF.
- Split documents into chunks using RecursiveCharacterTextSplitter.
- Generate embeddings using NVIDIA AI Endpoints.
- Store document vectors using ChromaDB.
- Retrieve relevant passages through similarity search.
- Expose document retrieval as an LLM tool.
- Use a LangGraph workflow to answer questions based on retrieved information.

## How to Run Locally

### Prerequisites

- Python 3.14+
- Git
- uv or pip
- API credentials for the model provider used by the selected experiment

### 1. Clone the repository

```bash
git clone https://github.com/ikraamasayed/Langgraph.git
cd Langgraph
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

The project dependencies are declared in `pyproject.toml`.

The uv workspace configuration currently needs correction because its referenced `AI_Search_Agent` member is not included in the visible repository.

After correcting the workspace configuration, use:

```bash
uv sync
```

Alternatively, install the dependencies required by the experiments:

```bash
pip install langgraph langchain langchain-core langchain-openai langchain-nvidia-ai-endpoints langchain-ollama langchain-chroma langchain-text-splitters chromadb pypdf python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root.

The scripts use different configuration names depending on the model provider.

Examples of required variable names:

```env
# Basic NVIDIA agent
model=
api_key=
base_url=

# ReAct / document drafting
tool_model=
tool_model_base_url=
tool_model_api_key=

# PDF RAG
fast_model=
open_router=
open_router_base_url=
code_embed_model=
embed_api_key=
```

Configure only the credentials required by the experiment you intend to run.

Never commit actual API credentials.

### 5. Run an experiment

```bash
python Agent1.py
```

Other experiments:

```bash
python Agent2.py
python ReAct.py
python drafter.py
python MY_RETRIEVER.py
```

The RAG experiment also requires the supplied PDF and a configurable local ChromaDB storage directory.

**Note:** These are individual experimental scripts, not a unified application. Some require additional configuration or code corrections before execution.

## What I Learned

- Graph-based workflow orchestration with LangGraph.
- State management using TypedDict and message reducers.
- LLM integration through LangChain.
- Tool definitions and tool calling.
- ReAct agent execution patterns.
- Conversation history management.
- Document ingestion and text chunking.
- Embeddings and vector databases.
- Semantic retrieval and RAG workflows.
- Integrating different LLM providers.

## Potential Improvements

- Organize experiments into independent modules with clear entry points.
- Introduce consistent environment configuration using Pydantic Settings.
- Remove machine-specific file paths.
- Improve graph routing and error handling.
- Add persistent conversation storage.
- Improve document citation and retrieval metadata.
- Add automated tests for graph execution and tool calling.
- Add a reproducible dependency lockfile.
- Introduce a simple Gradio interface for selected experiments.
- Add Docker support where appropriate.

## Development Status

This repository is a collection of learning experiments and prototypes rather than a unified production-ready application.

Some implementations demonstrate working workflow patterns in code, while runtime reproducibility, testing, and documentation still require improvement.

**Author:** [Ikraama Sayed](https://github.com/ikraamasayed)
