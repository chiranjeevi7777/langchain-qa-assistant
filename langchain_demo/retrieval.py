"""Simple retrieval using Groq API directly."""

import logging
import json
from typing import List, Tuple
import requests

from langchain_demo.config import get_groq_api_key, LLM_MODEL, LLM_TEMPERATURE, TOP_K_DOCS, GROQ_API_URL
from langchain_demo.ingest import get_documents

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_api_key() -> str:
    """Get Groq API key (lazy loaded)."""
    return get_groq_api_key()


def retrieve_relevant_docs(question: str, documents: List[dict]) -> List[Tuple[int, dict]]:
    """Find relevant documents using simple keyword matching."""
    # Simple BM25-like ranking: score by word overlap
    question_words = set(question.lower().split())
    
    scores = []
    for doc in documents:
        content_words = set(doc["content"].lower().split())
        overlap = len(question_words & content_words)
        scores.append((overlap, doc))
    
    # Sort by score (descending) and return top K with scores
    scores.sort(key=lambda x: x[0], reverse=True)
    return scores[:TOP_K_DOCS]


def answer_question(question: str) -> Tuple[str, List[dict]]:
    """Answer a question using retrieval + Groq."""
    logger.info(f"[INFO] Retrieving documents for: '{question}'")
    
    documents = get_documents()
    relevant_docs = retrieve_relevant_docs(question, documents)
    
    if relevant_docs:
        logger.info(f"  → Found {len(relevant_docs)} relevant documents")
        for i, doc in enumerate(relevant_docs, 1):
            logger.info(f"    {i}. {doc['source']}")
    
    # Build context from retrieved docs
    context = "\n\n".join([f"From {doc['source']}:\n{doc['content']}" for doc in relevant_docs])
    
    # Ask Sambanova
    prompt = f"""Use the provided documents to answer this question accurately.
If the documents don't contain the info, say "I don't have that information".

Documents:
{context}

Question: {question}

Answer:"""
    
    api_key = get_api_key()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": LLM_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": LLM_TEMPERATURE,
    }
    
    try:
        response = requests.post(
            f"{GROQ_API_URL}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        result = response.json()
        answer = result["choices"][0]["message"]["content"]
        return answer, relevant_docs
    except requests.exceptions.RequestException as e:
        logger.error(f"API Error: {e}")
        raise
