# LangChain Q&A Assistant Demo

A minimal, educational Python project demonstrating core LangChain concepts through a working Q&A assistant with retrieval, agents, tools, and memory.

**Perfect for:** Learning how LangChain works by building and reading production-simple code.

---

## What's Inside?

This project demonstrates five key LangChain building blocks:

### 1. **LLM Wrapper** (`langchain_demo/config.py`, `langchain_demo/retrieval.py`)
- How LangChain wraps OpenAI's API using `ChatOpenAI`
- Manages API keys, model selection, and temperature (creativity)
- Handles retries and error handling transparently

### 2. **Embeddings & Vector Store** (`langchain_demo/ingest.py`)
- Convert text → numerical vectors using `OpenAIEmbeddings`
- Store vectors locally in ChromaDB for semantic search
- Retrieve similar documents without scanning all documents each time

### 3. **Chains** (`langchain_demo/retrieval.py`)
- `RetrievalQA`: Combines retriever + LLM + prompt template
- Prompt templates: Instruct the LLM how to use context
- Shows how chains orchestrate components

### 4. **Agents & Tools** (`langchain_demo/agent.py`, `langchain_demo/tools.py`)
- Agent decides dynamically: Use calculator? Retrieve docs? Answer directly?
- Tools: Functions the agent can call (example: safe calculator)
- Demonstrates agent loop: think → act → observe → loop

### 5. **Memory** (`langchain_demo/memory.py`)
- Buffer memory: Keep last 3 chat exchanges
- Enables context: "What?" → "LangChain" → "How does it work?" (understands "it")
- Shows how memory is included in prompts

---

## Quick Start

### Prerequisites
- Python 3.10+
- OpenAI API key ([get one here](https://platform.openai.com/api-keys))

### Installation

```bash
# Clone or download this project
cd langchain-qa-assistant

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set your API key
export OPENAI_API_KEY="sk-your-key-here"  # macOS/Linux
# OR
set OPENAI_API_KEY=sk-your-key-here       # Windows CMD
# OR
$env:OPENAI_API_KEY="sk-your-key-here"    # Windows PowerShell
```

### Build the Vector Store

```bash
python app.py index
```

This will:
1. Read markdown files from `data/sample_docs/`
2. Split them into chunks
3. Generate embeddings using OpenAI
4. Store in local `vectorstore/` folder

**Learn what it does:** Open `langchain_demo/ingest.py` and read the `build_index()` function.

### Start Chat

```bash
python app.py chat
```

Now ask questions! The assistant will:
- Use the **retrieval chain** to answer knowledge questions (searches indexed docs)
- Use the **calculator** tool for math questions
- Maintain **memory** of your last 3 exchanges

**Examples to try:**
- "What is LangChain?"
- "How do embeddings work?"
- "What's 42 + 15?"
- "How does vector search work?" (follow-up: uses memory to understand context)

### Debug Mode

```bash
python app.py chat --debug
```

Shows:
- Agent's reasoning: Is this a math question? Should I retrieve docs?
- Which tool was used: `[RETRIEVAL]`, `[CALCULATOR]`, or `[LLM_ONLY]`
- Memory state: What previous exchanges are stored

---

## File Structure & LangChain Mapping

```
langchain-qa-assistant/
├── app.py                          # CLI entrypoint (index & chat commands)
├── requirements.txt                # Dependencies
├── README.md                       # This file
│
├── langchain_demo/
│   ├── __init__.py
│   ├── config.py                   # 🔧 Environment & LLM configuration
│   ├── ingest.py                   # 📚 Embeddings & VectorStore (RAG indexing)
│   ├── retrieval.py                # 🔗 RetrievalQA Chain + Prompt Templates
│   ├── tools.py                    # 🛠️ Tools (calculator example)
│   ├── agent.py                    # 🤖 Agent (decision-making loop)
│   └── memory.py                   # 💾 Conversational Memory
│
├── data/
│   └── sample_docs/                # 5 markdown files to index
│       ├── 01_what_is_langchain.md
│       ├── 02_embeddings_and_vectors.md
│       ├── 03_langchain_chains.md
│       ├── 04_agents_and_tools.md
│       └── 05_memory.md
│
├── tests/
│   ├── __init__.py
│   ├── test_retrieval.py           # Unit tests: embedding & retrieval
│   └── test_tools.py               # Unit tests: calculator tool
│
├── vectorstore/                    # Created after `python app.py index`
│   └── [ChromaDB files]
│
└── scripts/                        # Optional helper scripts
```

---

## What to Open First (Learning Checkpoints)

### Beginner Path

1. **Understand Config:**
   - Open: [`langchain_demo/config.py`](langchain_demo/config.py)
   - Learn: How to manage API keys, model parameters, and paths safely

2. **Understand Embeddings & Indexing:**
   - Open: [`langchain_demo/ingest.py`](langchain_demo/ingest.py)
   - Focus on: `load_documents()`, `build_index()`, `get_vectorstore()`
   - Learn: How text becomes vectors, text splitting, vector store creation

3. **Understand Chains:**
   - Open: [`langchain_demo/retrieval.py`](langchain_demo/retrieval.py)
   - Focus on: `RETRIEVAL_PROMPT`, `create_retrieval_chain()`, `answer_question()`
   - Learn: Prompt templates, how retriever + LLM + prompt combine

4. **Understand Tools & Agents:**
   - Open: [`langchain_demo/tools.py`](langchain_demo/tools.py) then [`langchain_demo/agent.py`](langchain_demo/agent.py)
   - Learn: Tool definition, safe evaluation, agent reasoning loop

5. **Understand Memory:**
   - Open: [`langchain_demo/memory.py`](langchain_demo/memory.py)
   - Learn: How buffer memory works, adding/retrieving exchanges

### Intermediate Path

- **Modify prompts:** Edit `RETRIEVAL_PROMPT_TEMPLATE` in `retrieval.py`; see how model behavior changes
- **Add a tool:** Add a new Tool in `tools.py` (e.g., "weather" or "search")
- **Change retrieval strategy:** Experiment with `chain_type` in `retrieval.py` ("refine", "map_reduce")

### Advanced Path

- **Use FAISS:** Replace ChromaDB with `FAISS` for larger-scale search
- **Use a local LLM:** Replace OpenAI with Ollama/Llama2 locally
- **Persistent memory:** Replace in-memory buffer with SQL/MongoDB
- **Streaming responses:** Use `streaming=True` in `ChatOpenAI`

---

## Running Tests

Tests verify embedding retrieval and calculator safety:

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_retrieval.py -v
pytest tests/test_tools.py -v

# Run with coverage
pytest tests/ --cov=langchain_demo
```

**What's tested:**
- `test_retrieval.py`: Document loading, embedding creation, vector search relevance
- `test_tools.py`: Math operations, safety (blocks `__import__`, `eval`, etc.)

---

## Architecture Diagram

```
User Input
   ↓
[Agent] - Thinks: "Do I need calculator or docs?"
   ├─→ Math question? → [Calculator Tool]
   │                        ↓
   │                    Safe Eval → Result
   │
   └─→ Knowledge question? → [Retriever]
                                   ↓
                          Vectorstore (Embeddings)
                                   ↓
                       Get Top-K Relevant Docs
                                   ↓
                         [Prompt Template]
                                   ↓
                             [LLM / ChatOpenAI]
                                   ↓
                              Response
                                   ↓
                         Store in [Memory]
                                   ↓
                          Return to User
```

---

## Key Concepts Explained

### Embeddings
Text → Numbers. "Hello" becomes `[0.1, -0.5, 0.3, ...]`. Similar meanings have similar embeddings.
- **Why:** Allows semantic search ("car" matches "vehicle" without exact word match)
- **Used in:** Retrieval chains, similarity search

### Vector Stores
Database that stores embeddings + original text.
- **ChromaDB:** Local, easy, good for demos
- **FAISS:** Fast, scales to millions of vectors
- **Others:** Pinecone, Weaviate, Milvus (production use)

### Chains
Sequence of calls: Prompt → LLM → Parser → (maybe another component).
- **LLMChain:** Simplest; formats prompt and calls model
- **RetrievalQA:** Retriever + LLM combo
- **ConversationChain:** Chains + Memory

### Agents
LLM + a loop + tools. Agent decides what to do, not following a fixed chain.
- **Think:** Should I use this tool? Do I have enough info?
- **Act:** Call a tool
- **Observe:** Get result
- **Loop:** Repeat until done

### Memory
Context from past interactions. Essential for multi-turn conversations.
- **Buffer (short-term):** Last N exchanges (what we use)
- **Summary (long-term):** Summarize old exchanges to fit context
- **Entity:** Track facts about specific entities

---

## Extending the Project

### Add a Web Search Tool
```python
# In tools.py
def web_search(query: str) -> str:
    # Use requests + BeautifulSoup or an API like SerpAPI
    pass

web_search_tool = Tool(
    name="web_search",
    func=web_search,
    description="Search the web for real-time info..."
)
```

### Use a Local LLM (Ollama)
```python
# In config.py or retrieval.py, replace ChatOpenAI with:
from langchain_community.llms import Ollama
llm = Ollama(model="llama2")  # Instead of ChatOpenAI
```

### Persistent Memory (SQLite)
```python
# Create a simple SQLite table to store exchanges
# Modify memory.py to read/write from DB instead of in-memory list
```

### Streaming Responses
```python
# In retrieval.py or agent.py:
llm = ChatOpenAI(..., streaming=True)
# Then iterate over chunks as they arrive
for chunk in llm.invoke(...):
    print(chunk, end="", flush=True)
```

### Multiple Agents
Create separate agents for different domains (docs, news, code) and route questions between them.

### Fine-tune Your Prompts
The biggest lever for improving quality without retraining. Experiment with:
- Explicit instructions: "Be concise", "Cite sources"
- Examples: Few-shot prompting
- Role: "You are an expert in X"
- Constraints: "Only answer if confident"

---

## Troubleshooting

### "OPENAI_API_KEY not found"
Make sure you've set your API key:
```bash
export OPENAI_API_KEY="sk-..."
# Then run:
python app.py index
```

### "Vectorstore not found"
Build it first:
```bash
python app.py index
```

### "RateLimitError from OpenAI"
Youhit the rate limit. Wait a moment and retry. To avoid:
- Batch requests
- Add delays between calls
- Use cheaper models (gpt-3.5-turbo vs gpt-4)

### Tests failing with "Could not build vectorstore"
Tests need to call OpenAI API. Make sure:
1. `OPENAI_API_KEY` is set
2. You have API quota and credits
3. Internet connection is active

---

## LangChain Learning Resources

- **Official Docs:** https://python.langchain.com/
- **Cookbook:** https://github.com/langchain-ai/langchain/tree/master/cookbook
- **Discord:** https://discord.gg/6adMQxSpJS

---

## Commit Messages (Suggested History)

If building this locally, here's a clean git history:

```
1. init: project skeleton and README
   - Set up folder structure
   - Add requirements.txt, config.py
   - Write comprehensive README

2. feat: add sample docs and ingestion pipeline
   - Create 5 markdown docs demonstrating LangChain concepts
   - Implement ingest.py (embeddings, text splitting, ChromaDB)
   - Add get_vectorstore() for later retrieval

3. feat: add retrieval QA chain
   - Implement retrieval.py with RetrievalQA
   - Add custom prompt template
   - Show how retriever + LLM combine

4. feat: add agent and calculator tool
   - Implement tools.py with safe calculator
   - Implement agent.py with decision-making loop
   - Agent routes between tools and retrieval

5. feat: add conversational memory
   - Implement memory.py (buffer of last 3 exchanges)
   - Integrate into agent loop
   - Debug output shows memory state

6. feat: add CLI entrypoint
   - app.py with argparse (index and chat commands)
   - Integration of all components
   - User-friendly prompts and logging

7. test: add unit tests for retrieval and tools
   - test_retrieval.py: embedding, indexing, search
   - test_tools.py: calculator safety and math
   - All tests runnable with pytest

8. docs: final README polish and examples
   - Add architecture diagram
   - Add learning checkpoints
   - Add troubleshooting
   - Suggest extensions
```

---

## Project Philosophy

**Minimal & Focused:**
- ~1000 lines of well-commented code
- One file per LangChain concept
- No heavy infrastructure

**Runs Locally:**
- No external databases (ChromaDB is local)
- Only API calls: OpenAI embeddings + LLM

**Educational:**
- Every function has a paragraph explanation
- Logs show what's happening ([INFO], [ERROR], [DEBUG])
- Code is readable > clever

**Production-Ready Patterns:**
- Environment variables for secrets
- Error handling with helpful messages
- Modular design (easy to extend)
- Unit tests for core logic

---

## License & Attribution

This project is provided as-is for educational purposes. Use freely, modify, and learn!

---

**Questions?** Read the code comments first—they're your best friend. Then check the LangChain docs.

Happy learning! 🚀
