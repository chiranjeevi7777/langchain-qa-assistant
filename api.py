"""Flask API for the Sambanova Chat Assistant."""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import logging
import sys
from pathlib import Path

# Add project to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from langchain_demo.agent import answer_with_agent
from langchain_demo.memory import ConversationMemory

# Setup Flask app
app = Flask(__name__, static_folder=str(project_root), static_url_path='')
CORS(app)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global memory (for demo - in production use sessions)
memory = ConversationMemory(buffer_size=10)


@app.route('/')
def index():
    """Serve the main frontend."""
    return send_from_directory(project_root, 'index.html')


@app.route('/index.html')
def index_html():
    """Serve the frontend directly."""
    return send_from_directory(project_root, 'index.html')
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "API is running"})


@app.route('/chat', methods=['POST'])
def chat():
    """Chat endpoint."""
    try:
        data = request.json
        question = data.get('message', '').strip()
        
        if not question:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        # Get answer using agent
        answer, tool_used = answer_with_agent(question, memory, debug=False)
        
        # Add to memory
        memory.add_exchange(question, answer)
        
        return jsonify({
            "success": True,
            "question": question,
            "answer": answer,
            "tool": tool_used,
            "memory_size": len(memory)
        })
    
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}", exc_info=True)
        return jsonify({"error": str(e)}), 500


@app.route('/memory', methods=['GET'])
def get_memory():
    """Get conversation memory."""
    try:
        history = memory.get_history_list()
        return jsonify({
            "success": True,
            "history": history,
            "size": len(history)
        })
    except Exception as e:
        logger.error(f"Error getting memory: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/memory', methods=['DELETE'])
def clear_memory():
    """Clear conversation memory."""
    try:
        memory.history = []
        return jsonify({
            "success": True,
            "message": "Memory cleared"
        })
    except Exception as e:
        logger.error(f"Error clearing memory: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/models', methods=['GET'])
def get_models():
    """Get available models info."""
    return jsonify({
        "model": "Meta-Llama-3.3-70B-Instruct",
        "provider": "Sambanova",
        "tier": "Free",
        "status": "Active"
    })


if __name__ == '__main__':
    logger.info("Starting  Chat API...")
    logger.info("🌐 Open http://localhost:5000/index.html in your browser")
    app.run(debug=False, host='localhost', port=5000)
