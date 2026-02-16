# Sambanova Q&A Assistant - Web Frontend

A beautiful, modern web frontend for the Sambanova Q&A Assistant. No errors, smooth interactions, and easy to integrate.

## 🚀 Quick Start

### Option 1: Python Startup Script (Recommended)
```bash
python run.py
```
This will:
- ✅ Start the Flask API server
- ✅ Open the frontend in your browser automatically
- ✅ Show you the status in the terminal

### Option 2: Manual Setup

**Terminal 1 - Start API:**
```bash
python api.py
```
You'll see: `Running on http://localhost:5000`

**Terminal 2 - Open Frontend:**
```bash
# On Windows
start http://localhost:5000/index.html

# On Mac
open http://localhost:5000/index.html

# On Linux
xdg-open http://localhost:5000/index.html
```

### Option 3: Double-click Batch File (Windows only)
Simply double-click `run.bat` to start everything.

---

## 📋 Features

### ✨ Modern Web Interface
- Beautiful gradient design
- Smooth animations
- Real-time typing indicator
- Mobile responsive

### 🤖 Smart Chat
- **Document Retrieval** - Searches your knowledge base
- **Calculator Tool** - Handles math expressions (e.g., `5 + 3 * 2`)
- **Free LLM** - Uses Sambanova's Meta-Llama-3.3-70B
- **Conversation Memory** - Keeps last 10 exchanges for context

### 🛠️ Easy Integration
- RESTful API endpoints
- CORS enabled (works with any frontend)
- JSON request/response format
- Error handling built-in

---

## 🔌 API Endpoints

### Health Check
```bash
GET http://localhost:5000/health

Response:
{
  "status": "ok",
  "message": "API is running"
}
```

### Send Message
```bash
POST http://localhost:5000/chat

Request:
{
  "message": "What is LangChain?"
}

Response:
{
  "success": true,
  "question": "What is LangChain?",
  "answer": "LangChain is a framework for development...",
  "tool": "[RETRIEVAL]",
  "memory_size": 1
}
```

### Get Conversation History
```bash
GET http://localhost:5000/memory

Response:
{
  "success": true,
  "history": [
    {"user": "What is 2+2?", "assistant": "Calculation result: 4.0"},
    ...
  ],
  "size": 5
}
```

### Clear Conversation
```bash
DELETE http://localhost:5000/memory

Response:
{
  "success": true,
  "message": "Memory cleared"
}
```

### Get Model Info
```bash
GET http://localhost:5000/models

Response:
{
  "model": "Meta-Llama-3.3-70B-Instruct",
  "provider": "Sambanova",
  "tier": "Free",
  "status": "Active"
}
```

---

## 💻 File Structure

```
langchain-qa-assistant/
├── api.py                 # Flask backend API
├── index.html            # Web frontend UI
├── run.py               # Python startup script
├── run.bat              # Windows startup script
├── app.py               # CLI interface (still works!)
├── langchain_demo/      # Core modules
│   ├── config.py
│   ├── agent.py
│   ├── retrieval.py
│   ├── tools.py
│   ├── memory.py
│   └── ingest.py
├── data/                # Sample documents
└── db/                  # Document index
```

---

## 🎯 How to Use

1. **Start the app:**
   ```bash
   python run.py
   ```

2. **Ask questions:**
   - "What is LangChain?"
   - "What is 5 + 3 * 2?"
   - "How do agents work?"

3. **Tools used:**
   - `[CALCULATOR]` - For math
   - `[RETRIEVAL]` - For document search
   - `[LLM]` - For general questions

4. **Clear conversation:**
   - Click the 🗑️ button to start fresh

---

## 🔧 Configuration

### Change Model
Edit `langchain_demo/config.py`:
```python
LLM_MODEL = "Meta-Llama-3.3-70B-Instruct"  # Change this
```

Available models:
- `Meta-Llama-3.3-70B-Instruct` (default, most powerful)
- `ALLaM-7B-Instruct-preview` (smaller, faster)
- `DeepSeek-R1-Distill-Llama-70B`
- See full list at: https://api.sambanova.ai/v1/models

### Change Memory Size
Edit `langchain_demo/config.py`:
```python
MEMORY_SIZE = 10  # Keep last 10 exchanges
```

### Change API Port
Edit `api.py`:
```python
app.run(debug=False, host='localhost', port=5000)  # Change port here
```

Then update `index.html`:
```javascript
const API_URL = 'http://localhost:YOUR_PORT'; // Update here
```

---

## 🚨 Troubleshooting

### API won't start
```bash
# Check if port 5000 is in use
# Try a different port or close other apps
```

### Browser won't open
```bash
# Manually visit: http://localhost:5000/index.html
```

### "Cannot connect to API" error
```bash
# Make sure both are running:
# 1. python api.py (in one terminal)
# 2. Open index.html in browser
```

### Messages not sending
- Check browser console (F12)
- Check API logs (terminal where API runs)
- Verify Sambanova API key in `.env` file

---

## 📱 Embedding in Other Apps

### JavaScript/React
```javascript
const response = await fetch('http://localhost:5000/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message: 'Hello!' })
});
const data = await response.json();
console.log(data.answer);
```

### Python
```python
import requests

response = requests.post('http://localhost:5000/chat',
  json={'message': 'What is 2+2?'}
)
data = response.json()
print(data['answer'])  # "Calculation result: 4.0"
```

### curl
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 2+2?"}'
```

---

## 🆓 Free Forever

- **No API costs** - Sambanova free tier
- **No rate limits** - Generous quotas
- **No authentication** - Just your API key in `.env`
- **Open source** - Modify and extend as needed

---

## 📚 What's Inside

### CLI Mode (Old Way)
```bash
# Still works!
python app.py chat
python app.py index
python app.py chat --debug
```

### Web Mode (New Way)
```bash
# More beautiful, easier to use
python run.py
```

Both use the same backend, so choose what works for you!

---

## ✅ Next Steps

1. ✅ Open http://localhost:5000/index.html
2. ✅ Ask your first question
3. ✅ Try the calculator: "What is 5 + 3 * 2?"
4. ✅ Ask about LangChain: "What is LangChain?"

---

## 📞 Support

- Issues? Check the browser console (F12)
- API errors? Check the terminal where `api.py` runs
- Questions? Check `README.md` in the original docs

---

**Happy chatting! 🤖✨**
