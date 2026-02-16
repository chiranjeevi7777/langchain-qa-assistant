"""Simple configuration."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def get_groq_api_key() -> str:
    """Get Groq API key."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("❌ GROQ_API_KEY not set. Add to .env file. Get free key at https://console.groq.com/")
    return api_key


def get_project_root() -> Path:
    return Path(__file__).parent.parent


def get_data_dir() -> Path:
    return get_project_root() / "data" / "sample_docs"


def get_db_dir() -> Path:
    return get_project_root() / "db"


LLM_MODEL = "llama-3.3-70b-versatile"
LLM_TEMPERATURE = 0.7
GROQ_API_URL = "https://api.groq.com/openai/v1"
MEMORY_SIZE = 3
TOP_K_DOCS = 3
