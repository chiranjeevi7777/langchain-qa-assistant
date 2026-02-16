# 📋 Detailed Project Analysis Prompt

Use this prompt with an LLM to generate a comprehensive report about the Groq Chatbot project.

---

## COMPREHENSIVE PROJECT ANALYSIS PROMPT

Please generate a detailed technical report on the "Groq Chatbot with Hybrid Retrieval" project. The report should cover:

### 1. **PROJECT OVERVIEW & GOALS**
- What is the main purpose of this project?
- What problems does it solve?
- What are the key features and capabilities?
- What technology stack is used and why?

### 2. **SYSTEM ARCHITECTURE**
- Create a detailed architecture diagram showing:
  - How components interact
  - Data flow from user input to output
  - Integration between frontend, API, LLM, and retrieval systems
- Explain the 3-tier intelligence system:
  - File Retrieval Layer
  - LLM Fallback Layer
  - Calculator Tool Layer

### 3. **DIRECTORY STRUCTURE OVERVIEW**
Explain the purpose of each directory:
```
langchain-qa-assistant/
├── data/sample_docs/          [PURPOSE]
├── db/                         [PURPOSE]
├── langchain_demo/             [PURPOSE]
├── scripts/                    [PURPOSE]
├── tests/                      [PURPOSE]
├── venv/                       [PURPOSE]
```

### 4. **CORE FILES - BACKEND ENGINE** (`langchain_demo/`)

#### 4.1 `config.py`
- What does this file do?
- Where is the API key loaded from?
- What are the key configuration variables?
- Why is Groq chosen over other LLMs?
- How are these configs used throughout the system?

#### 4.2 `agent.py` (The Brain)
- What is the agent's main responsibility?
- How does it decide between:
  - Calculator tool
  - File retrieval
  - LLM response
- Explain the `parse_tool_call()` function
- Explain the `answer_with_agent()` function - step by step
- How does it handle errors?
- What does each tool indicator ([CALCULATOR], [FILES], [LLM]) mean?

#### 4.3 `retrieval.py` (File Search Engine)
- How does document retrieval work?
- Explain the keyword matching/BM25 scoring algorithm
- What does `retrieve_relevant_docs()` do?
- How are relevance scores calculated?
- What is TOP_K_DOCS and why is it important?
- How does it integrate with the agent?

#### 4.4 `ingest.py` (Document Loader)
- What is the purpose of this module?
- How are .md files discovered and loaded?
- What format do documents have after loading?
- Where are documents stored (in-memory vs disk)?
- How often are documents reloaded?

#### 4.5 `memory.py` (Conversation Memory)
- What is ConversationMemory?
- Why is conversation memory important?
- How does the circular buffer work?
- Why keep only last 10 conversations?
- How is memory used in the agent?

#### 4.6 `tools.py` (Calculator Tool)
- What tools are available?
- How does the calculator work?
- Why is AST-based evaluation used instead of eval()?
- What operations are blocked for security?
- How are tool results formatted?

### 5. **FRONTEND FILES**

#### 5.1 `index.html`
- What UI framework is used (or vanilla HTML)?
- What are the main UI components?
- How does the message sending work?
- How are responses displayed?
- How does the typing indicator work?
- Mobile responsiveness features?
- Any special styling or animations?

#### 5.2 `api.py` (Flask Backend API)
- What is Flask's role in this project?
- What are ALL the API endpoints and their purposes?
- Explain each endpoint:
  - GET / (INDEX)
  - POST /chat (MAIN)
  - GET /memory
  - GET /models
  - GET /health
- How does the API communicate with the agent?
- How is memory managed across requests?
- Error handling strategy?

### 6. **DATA FLOW**

Create a detailed flow diagram showing:

```
User Input
    ↓
HTML Form (index.html)
    ↓
POST /chat API (api.py)
    ↓
Agent (agent.py)
    ├─→ Parse tool call?
    │   ├─→ Yes: Call tool (tools.py)
    │   └─→ No: Continue...
    ├─→ Try file retrieval (retrieval.py)
    │   ├─→ Found relevant docs? [FILES]
    │   └─→ No: Use LLM
    ├─→ Call Groq LLM (config.py)
    └─→ Format response [LLM] or [CALCULATOR]
       ↓
Store in Memory (memory.py)
       ↓
Return JSON to Frontend
       ↓
Display to User (index.html)
```

### 7. **HYBRID RETRIEVAL SYSTEM**

Explain in detail:
- When does it retrieve from files vs use LLM?
- What happens if a question matches your .md files?
- What happens if a question doesn't match?
- How is the relevance score decided?
- What's the threshold for "relevant enough"?
- Can questions combine both retrieval and LLM?

### 8. **CONFIGURATION FILES**

#### 8.1 `.env`
- What is stored here?
- Why is it never committed to git?
- What happens if GROQ_API_KEY is missing?

#### 8.2 `requirements.txt`
- What are the 5 core dependencies?
- Why each dependency?
- What was removed and why?
  - Why not use LangChain?
  - Why not use OpenAI SDK?

#### 8.3 `.gitignore`
- What files are ignored and why?
- What about venv/ and __pycache__/?

### 9. **DOCUMENTS & KNOWLEDGE BASE**

#### 9.1 `data/sample_docs/`
- What .md files are here?
- How are they indexed?
- What information do they contain?
- Can users add their own files?

#### 9.2 `db/documents.json`
- What is this file?
- How is it generated?
- What format does it use?

### 10. **DEPENDENCY & INTEGRATION ANALYSIS**

Create a dependency map:
```
agent.py depends on:
  ├── config.py (for API keys, model name)
  ├── tools.py (for calculator)
  ├── retrieval.py (for file search)
  └── memory.py (for conversation history)

retrieval.py depends on:
  ├── config.py (for configs)
  └── ingest.py (for documents)

api.py depends on:
  ├── agent.py (for answering)
  └── memory.py (for storing conversations)

index.html depends on:
  └── api.py (REST API)
```

### 11. **REQUEST-RESPONSE CYCLE**

Detail what happens in these scenarios:

**Scenario 1: Question matches .md files**
- User asks: "What is LangChain?"
- Step-by-step process through each module
- Final response format

**Scenario 2: General knowledge question**
- User asks: "What is Python?"
- Step-by-step process through each module
- How LLM is called with Groq

**Scenario 3: Math question**
- User asks: "What is 50 * 2?"
- How tool call is detected
- Calculator execution
- Response format

### 12. **ERROR HANDLING**

- What happens if API key is missing?
- What if Groq API fails?
- What if document retrieval fails?
- What if calculator encounters invalid math?
- How are errors communicated to users?
- Logging and debugging capabilities?

### 13. **PERFORMANCE CONSIDERATIONS**

- Why is keyword-based retrieval used vs neural embeddings?
- Why keep only 10 memory exchanges?
- Why is document indexing done on startup?
- How fast are responses (typical latency)?
- Bottlenecks and optimization opportunities?

### 14. **SECURITY ASPECTS**

- API key storage (.env)
- Calculator uses AST not eval()
- What injection attacks are prevented?
- What could be improved?

### 15. **EXTENSIBILITY**

- How to add new tools?
- How to add new documents?
- How to change the LLM model?
- How to modify retrieval algorithm?
- How to add authentication?

### 16. **DEPLOYMENT READY ASPECTS**

- What would need to change for production?
- How to deploy this on:
  - Heroku
  - AWS Lambda
  - Docker container
- Rate limiting considerations?
- Database for persistent memory?

### 17. **FILE CONTRIBUTION SUMMARY TABLE**

Create a comprehensive table:

| File | Lines | Purpose | Entry Point | Key Functions | Dependencies |
|------|-------|---------|-------------|----------------|--------------|
| config.py | ~35 | Config & API | get_groq_api_key() | load settings | dotenv |
| agent.py | ~160 | Main reasoning | answer_with_agent() | routing logic | config, tools, retrieval, memory |
| retrieval.py | ~88 | Search docs | retrieve_relevant_docs() | scoring | config, ingest |
| ingest.py | ~50 | Load docs | get_documents() | indexing | config |
| memory.py | ~40 | Store history | ConversationMemory | buffer mgmt | - |
| tools.py | ~35 | Calculator | call_tool() | eval math | ast |
| api.py | ~115 | REST API | /chat endpoint | routes | flask, agent, memory |
| index.html | ~14KB | Web UI | inline | user interaction | vanilla JS |

### 18. **COMPLETE WORKFLOW SUMMARY**

Provide a narrative flow:
- "When a user opens index.html..."
- "When a user types a question..."
- "How the agent decides..."
- "What the LLM receives..."
- "How the response is formatted..."
- "What the user sees..."

### 19. **TECHNOLOGY CHOICES EXPLAINED**

- Why Flask instead of FastAPI?
- Why Groq instead of OpenAI?
- Why keyword matching instead of embeddings?
- Why circular buffer for memory?
- Why AST for calculator?

### 20. **COMPLETE PROJECT CHECKLIST**

Verify:
- ✅ All imports resolved
- ✅ All functions documented
- ✅ Error handling complete
- ✅ API endpoints working
- ✅ Frontend serving
- ✅ Documents indexed
- ✅ Tools functioning
- ✅ Memory tracking
- ✅ Logging in place
- ✅ Groq integration

---

## OUTPUT FORMAT REQUIRED

Please structure the report with:
1. Executive Summary (1 page)
2. Architecture Overview (with diagrams)
3. Detailed File-by-File Analysis
4. Data Flow Diagrams
5. Integration Points
6. Usage Examples
7. Performance Metrics
8. Future Improvements
9. Deployment Guide
10. FAQ Section

Use code snippets to illustrate key concepts.
Make it comprehensive enough for a new developer to understand the entire system in 30 minutes.

---

**END OF PROMPT**
