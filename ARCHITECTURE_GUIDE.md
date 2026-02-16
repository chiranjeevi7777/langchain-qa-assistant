# 🏗️ Project Architecture & File Contribution Guide

## Quick Overview

```
GROQ CHATBOT WITH HYBRID RETRIEVAL
├─ Frontend Layer (Browser)
│  └─ index.html (Beautiful UI)
├─ API Layer (Flask)
│  └─ api.py (REST Endpoints)
├─ Logic Layer (Core Engine)
│  ├─ agent.py (Brain/Router)
│  ├─ retrieval.py (Search)
│  ├─ ingest.py (Loader)
│  ├─ tools.py (Calculator)
│  ├─ memory.py (History)
│  └─ config.py (Settings)
├─ Data Layer
│  ├─ data/sample_docs/ (.md files)
│  └─ db/documents.json (Index)
└─ Environment
   └─ .env (API Key)
```

---

## 📁 FILE-BY-FILE BREAKDOWN

### 🎯 **CORE ENGINE** (`langchain_demo/`)

#### 1. **config.py** (Configuration Hub)
**Size:** ~35 lines | **Type:** Configuration Module

**What it does:**
- Loads Groq API key from .env
- Defines LLM model settings
- Sets API endpoints
- Configures system parameters

**Key Variables:**
```python
GROQ_API_KEY = "YOUR_API_KEY_HERE"  # Set via .env file
LLM_MODEL = "llama-3.3-70b-versatile"
GROQ_API_URL = "https://api.groq.com/openai/v1"
MEMORY_SIZE = 3
TOP_K_DOCS = 3
```

**Functions:**
- `get_groq_api_key()` - Validates & returns API key
- `get_project_root()` - Returns base directory
- `get_data_dir()` - Points to knowledge base
- `get_db_dir()` - Points to index storage

**How it's used:**
- Imported by: agent.py, retrieval.py, ingest.py
- Called first thing to validate setup
- Globals accessed throughout system

---

#### 2. **agent.py** (The Brain) 🧠
**Size:** ~162 lines | **Type:** Core Intelligence

**What it does:**
- Routes incoming questions to appropriate handlers
- Asks Groq LLM for responses
- Detects tool calls (math expressions)
- Tries file retrieval if no tool detected
- Falls back to pure LLM if retrieval fails
- Formats final responses with tool indicators

**Main Function: `answer_with_agent(question, memory, debug=False)`**

**Process Flow:**
```
1. Build prompt with available tools
2. Include conversation memory context
3. Call Groq LLM API
4. Parse response for tool calls
5. If tool found → execute tool
6. Else → try file retrieval
7. Else → use pure LLM response
8. Return formatted answer
```

**Key Functions:**
- `parse_tool_call(response_text)` - Extract TOOL: [name] with INPUT: [value]
- `get_tools_description()` - Lists available tools
- `get_api_key()` - Gets API key lazily
- `run_agent_loop()` - Interactive CLI mode

**Tool Indicators:**
- `[CALCULATOR]` - Math expression detected & solved
- `[FILES]` - Answer found in your markdown files
- `[LLM]` - General knowledge from Groq

**How it's used:**
- Called by api.py POST /chat endpoint
- Returns (answer, tool_indicator) tuple
- Central decision-making point

---

#### 3. **retrieval.py** (Document Search Engine) 🔍
**Size:** ~88 lines | **Type:** Search & Ranking

**What it does:**
- Loads indexed documents
- Scores documents by relevance
- Returns top K most relevant documents
- Ranks by keyword overlap (BM25-like scoring)

**Algorithm: Keyword Overlap Scoring**
```
For each document:
  1. Extract words from question
  2. Extract words from document content
  3. Find intersection (common words)
  4. Score = count of common words
  5. Rank by score (highest first)
```

**Key Functions:**
- `retrieve_relevant_docs(question, documents)` - Main search function
- `answer_question(question)` - Old function (deprecated in UI but still used)

**Example:**
```
Question: "What is LangChain?"
Words: {what, is, langchain}

Document 1: "LangChain is a framework..."
Score: 3 (all 3 words match)

Document 2: "Python is a language..."
Score: 2 (is, language - only 2 match)

Result: Return Document 1 first
```

**How it's used:**
- Called by agent.py when no tool detected
- Returns top 3 documents (TOP_K_DOCS)
- Scores >= 1 considered relevant
- Score = 0 means no match → fallback to LLM

---

#### 4. **ingest.py** (Document Loader) 📚
**Size:** ~50 lines | **Type:** Data Ingestion

**What it does:**
- Discovers .md files in data/sample_docs/
- Reads and parses markdown content
- Creates document objects with metadata
- Stores in-memory for fast access
- Saves JSON index to db/documents.json

**Key Functions:**
- `get_documents()` - Load all indexed documents
- `build_index()` - Rebuild index from scratch

**Document Format:**
```python
{
    "path": "data/sample_docs/langchain.md",
    "content": "# What is LangChain?..."
}
```

**Indexing Process:**
1. Scan data/sample_docs/ for .md files
2. Read each file
3. Store in-memory list
4. Save to db/documents.json

**How it's used:**
- Called on app startup
- get_documents() retrieves cached docs
- New docs require rebuild_index()
- Result passed to retrieval.py

---

#### 5. **memory.py** (Conversation Memory) 💾
**Size:** ~40 lines | **Type:** State Management

**What it does:**
- Maintains last N conversation exchanges
- Circular buffer (old chats get dropped)
- Formats history for LLM context
- Allows agent to reference past context

**ConversationMemory Class:**
```python
class ConversationMemory:
    def __init__(self, buffer_size=10):
        self.buffer_size = buffer_size
        self.exchanges = []  # List of (question, answer) tuples
    
    def add_exchange(question, answer):
        # Add new Q&A
        # Remove oldest if buffer full
    
    def get_history_string():
        # Format for LLM prompt
        # "Q: ...\nA: ...\nQ: ...\nA: ...\n"
```

**Why useful:**
- LLM can reference previous questions
- Context-aware responses
- More natural conversations

**Why circular?**
- Limited memory context window
- Prevents token overflow in prompts
- Keeps only recent important history

**How it's used:**
- Global instance in api.py
- Passed to agent.py
- Included in LLM prompts
- 10 exchanges = ~200-400 tokens

---

#### 6. **tools.py** (Callable Tools) 🔧
**Size:** ~35 lines | **Type:** Tool Library

**What it does:**
- Provides callable tools for agent
- Includes calculator for math
- Extensible for adding new tools

**Tool: Calculator**
```python
Tool(
    name="calculator",
    description="For math calculations",
    func=safe_eval
)
```

**Why AST not eval()?**
```python
# AST (SAFE) - Parses, doesn't execute
ast.parse("50 * 2")  # ✅ Safe for untrusted input

# eval() (DANGEROUS) - Executes everything!
eval("50 * 2")  # ✅ Works but vulnerable
eval("__import__('os').system('rm -rf /')")  # ❌ DISASTER!
```

**Blocked Operations:**
- No imports
- No function calls
- No variable access
- Only math: +, -, *, /, %, //, **

**How it's used:**
- Agent detects "TOOL: calculator with INPUT: 50 * 2"
- calls call_tool("calculator", "50 * 2")
- Returns result wrapped in response

---

### 🌐 **API & FRONTEND**

#### 7. **api.py** (Flask Backend) 🚀
**Size:** ~115 lines | **Type:** Web API

**What it does:**
- Serves REST API endpoints
- Serves static HTML frontend
- Manages global memory
- Handles request/response

**Key Endpoints:**

```
GET /
  - Serves index.html
  - Static file serving
  - Status: 200 OK

POST /chat
  - Main endpoint
  - Body: {"message": "question"}
  - Returns: {
      "success": true,
      "question": "...",
      "answer": "...",
      "tool": "[FILES]",
      "memory_size": 3
    }

GET /memory
  - Returns conversation history
  - For debugging/inspection

GET /models  
  - Returns available models

GET /health
  - Returns: {"status": "ok"}
```

**Request Flow:**
```
POST /chat with {"message": "What is LangChain?"}
    ↓
Extract question
    ↓
call answer_with_agent(question, memory)
    ↓
Store in global memory
    ↓
Return JSON response
    ↓
JS fetch receives response
    ↓
Frontend displays answer
```

**Error Handling:**
- 400: Empty message
- 500: Agent error (Groq API failure, etc.)
- Returns error dict with details

---

#### 8. **index.html** (Web UI) 🎨
**Size:** ~14 KB | **Type:** Frontend Interface

**What it does:**
- Beautiful gradient UI for chatbot
- Sends/receives messages via API
- Displays conversation history
- Shows typing indicators
- Mobile responsive

**UI Components:**
```html
1. Header
   - Logo/title
   - Model info

2. Chat Display
   - Message history
   - User vs Assistant styling
   - Tool indicators

3. Input Area
   - Text input field
   - Send button
   - Typing indicator

4. Buttons
   - Clear conversation
   - Settings (future)
```

**JavaScript Functions:**
- `sendMessage()` - POST to /chat
- `displayMessage()` - Show in UI
- `showTyping()` - Indicator animation
- `clearChat()` - Reset conversation

**Features:**
- Auto-scroll to newest messages
- Timestamp on each message
- Tool labels (FILES/LLM/CALCULATOR)
- Mobile friendly
- Smooth animations

---

### 📁 **DATA & CONFIGURATION**

#### 9. **data/sample_docs/** (Knowledge Base)
**Type:** Markdown Knowledge Base

**Contains 5 Sample Documents:**
1. **langchain.md** - What is LangChain?
2. **embeddings.md** - How embeddings work
3. **chains.md** - LangChain chains explained
4. **agents.md** - Agents and tools
5. **memory.md** - Memory in conversational AI

**How Used:**
- Indexed by ingest.py
- Searched by retrieval.py
- Questions about these topics get [FILES] responses

---

#### 10. **.env** (Environment Variables)
**Type:** Configuration Secrets

```
# Groq API Key
GROQ_API_KEY=YOUR_API_KEY_HERE
```

**Why:**
- Never commit secrets to git
- Load from environment
- Different per deployment
- Easy to rotate keys

---

#### 11. **requirements.txt** (Dependencies)
**Type:** Python Package List

```
requests==2.32.5          # HTTP client for Groq API
python-dotenv==1.0.0      # Load .env file
pytest==7.4.3             # Testing framework
flask==3.0.0              # Web framework
flask-cors==4.0.0         # CORS support
```

**Why These?**
- **requests**: Direct API calls to Groq (lightweight)
- **dotenv**: Secure API key loading
- **flask**: Minimal web server
- **flask-cors**: Allow JavaScript requests
- **pytest**: Test the code

**What's NOT included?**
- No LangChain (simplified, direct API)
- No OpenAI (using Groq now)
- No Pandas (no data processing)

---

## 🔄 **DATA FLOW DIAGRAM**

### Complete Request Cycle:

```
┌─────────────────────────────────────────────────────────────┐
│ USER BROWSER (index.html)                                   │
│                                                             │
│  User types: "What is LangChain?"                          │
│  Clicks Send Button                                         │
│                                                             │
│  JavaScript: fetch("POST /chat", {message: "..."})         │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────────┐
│ FLASK API (api.py)                                          │
│                                                             │
│  Receives POST /chat                                        │
│  Extracts question from JSON                                │
│  Calls: answer_with_agent(question, memory)                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────────┐
│ AGENT (agent.py) - THE BRAIN                                │
│                                                             │
│  1. Formats prompt with:                                    │
│     - Tools list                                            │
│     - Memory context                                        │
│     - User question                                         │
│                                                             │
│  2. Calls Groq API:                                         │
│     POST https://api.groq.com/openai/v1/chat/completions   │
│     Headers: Authorization: Bearer {API_KEY}               │
│     Body: {model, messages, temperature}                   │
│                                                             │
│  3. Gets response: "TOOL: calculator with INPUT: ..."      │
│                                                             │
│  4. Parses response:                                        │
│     - Extracts tool name & input                           │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         ↓                       ↓
    ┌─────────────┐         ┌──────────────────┐
    │ TOOL CALL?  │         │ NO TOOL CALL     │
    │ (Math)      │         │                  │
    └──────┬──────┘         └────────┬─────────┘
           │                        │
      Yes  │ No                     │
           │                        ↓
           │                  ┌──────────────────┐
           │                  │ TRY FILE SEARCH  │
           │                  │ (retrieval.py)   │
           │                  │                  │
           ↓                  │ Score documents  │
    ┌────────────────┐        │ Match keywords   │
    │ CALCULATOR     │        │                  │
    │ (tools.py)     │        │ Returns top 3    │
    │                │        │                  │
    │ Safe evaluate  │        └────────┬─────────┘
    │ 50 * 2 = 100   │                 │
    │                │         ┌───────┴────────┐
    └────────┬───────┘         │                │
             │            Found docs?       No  │
             │                 │                │
             The indicator      │ Yes           ↓
          [CALCULATOR]         │           Use LLM
             │                 ↓           [LLM]
             │         Return from Files
             │         [FILES]
             │                 │
             └─────────┬───────┘
                       │
                       ↓
           ┌─────────────────────────┐
           │ ADD TO MEMORY           │
           │ memory.add_exchange()   │
           │ Keeps last 10           │
           └────────────┬────────────┘
                        │
                        ↓
           ┌─────────────────────────┐
           │ RETURN JSON             │
           │ {                       │
           │   answer: "100",        │
           │   tool: "[CALCULATOR]"  │
           │ }                       │
           └────────────┬────────────┘
                        │
                        ↓
         ┌──────────────────────────────────┐
         │ FLASK: JSON Response to Browser  │
         └──────────────────────────────────┘
                        │
                        ↓
         ┌──────────────────────────────────┐
         │ JAVASCRIPT: receive response     │
         │ Parse JSON                       │
         │ displayMessage(answer)           │
         └──────────────────────────────────┘
                        │
                        ↓
         ┌──────────────────────────────────┐
         │ HTML: Display answer to user     │
         │ Show tool: [CALCULATOR]          │
         │ Scroll to bottom                 │
         └──────────────────────────────────┘
```

---

## 🎯 **3-TIER DECISION LOGIC**

```
Question: "What is 50 * 2?"
├─ Agent checks: Is this a math expression?
├─ YES → Call Calculator Tool
├─ Return: [CALCULATOR] Calculation result: 100

Question: "What is LangChain?"
├─ Agent checks: Is this a math expression?
├─ NO → Try file retrieval
├─ Search score: 3 (all keywords match)
├─ Found relevant docs!
├─ Return: [FILES] Content from langchain.md

Question: "Who is the president of USA?"
├─ Agent checks: Is this a math expression?
├─ NO → Try file retrieval
├─ Search score: 0 (no keywords match)
├─ No relevant docs found
├─ Use LLM: Ask Groq
├─ Return: [LLM] LLM Response from Groq
```

---

## 📊 **DEPENDENCY TREE**

```
index.html
└── api.py (REST API)
    ├── agent.py (Brain)
    │   ├── config.py (Settings)
    │   ├── tools.py (Calculator)
    │   ├── retrieval.py
    │   │   ├── config.py
    │   │   └── ingest.py
    │   │       └── config.py
    │   └── memory.py
    ├── memory.py (Global)
    └── CORS headers (flask-cors)

agent.py
├── config.py
├── tools.py
├── retrieval.py
└── memory.py

retrieval.py
├── config.py
└── ingest.py

ingest.py
└── config.py

tools.py
└── ast (Python stdlib)

memory.py
└── (no dependencies)

config.py
└── python-dotenv

api.py
└── flask, flask-cors
```

---

## ✅ **KEY FILES SUMMARY TABLE**

| File | Lines | Purpose | Owner | Calls | Called By |
|------|-------|---------|-------|-------|-----------|
| config.py | 35 | Load settings | System | - | agent, retrieval, ingest |
| agent.py | 162 | Route & reason | Brain | config, tools, retrieval, memory, groq_api | api |
| retrieval.py | 88 | Search docs | Search | ingest, config | agent |
| ingest.py | 50 | Load docs | Data | config | retrieval |
| memory.py | 40 | History | State | - | agent, api |
| tools.py | 35 | Tools | Utils | ast | agent |
| api.py | 115 | Web server | Frontend | agent, memory, flask | browser |
| index.html | 14KB | UI | Frontend | api | user |
| .env | 1 | Secrets | Config | - | config |
| requirements.txt | 5 | Packages | Config | - | pip |

---

## 🚀 **COMPLETE SYSTEM SUMMARY**

**When user opens http://localhost:5000:**
1. Browser loads index.html from api.py
2. Beautiful UI appears with chat interface
3. User types a question
4. JavaScript sends POST /chat request
5. api.py receives, calls agent.py
6. agent.py decides: math → tools Vs. document search vs. LLM
7. Response comes back with tool indicator
8. api.py returns JSON
9. JavaScript displays response with tool label
10. Memory is updated for future context

**The genius is the 3-tier system:**
- Try calculator (instant)
- Try document search (relevant to your files)
- Fall back to Groq LLM (general knowledge)

All in fraction of a second! ⚡

---

## 📚 **USE THE ANALYSIS PROMPT**

Generated comprehensive report using:
```
PROJECT_ANALYSIS_PROMPT.md
```

Copy this prompt and use with Claude/ChatGPT to generate detailed report.

---

**Your complete project is ready! 🎉**
