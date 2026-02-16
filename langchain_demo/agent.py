"""Simple agent that decides to use tools or retrieval."""

import re
import logging
import requests
from typing import Tuple

from langchain_demo.config import get_groq_api_key, LLM_MODEL, LLM_TEMPERATURE, GROQ_API_URL
from langchain_demo.tools import get_tools, call_tool
from langchain_demo.retrieval import answer_question
from langchain_demo.memory import ConversationMemory

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_api_key() -> str:
    """Get Groq API key (lazy loaded)."""
    return get_groq_api_key()


def get_tools_description() -> str:
    """Generate tools description for the agent."""
    tools = get_tools()
    descriptions = []
    for tool in tools:
        descriptions.append(f"- {tool.name}: {tool.description}")
    return "\n".join(descriptions)


def parse_tool_call(response_text: str) -> Tuple[str | None, str | None]:
    """Parse agent response to extract tool call."""
    pattern = r"TOOL:\s*(\w+)\s+with\s+INPUT:\s*(.+?)(?:\n|$)"
    match = re.search(pattern, response_text, re.IGNORECASE)

    if match:
        tool_name = match.group(1).strip().lower()
        tool_input = match.group(2).strip()
        return tool_name, tool_input

    return None, None


def answer_with_agent(
    question: str,
    memory: ConversationMemory,
    debug: bool = False,
) -> Tuple[str, str]:
    """Answer a question using agent reasoning."""
    if debug:
        logger.info("[DEBUG] Agent thinking...")

    tools_desc = get_tools_description()
    memory_str = memory.get_history_string()

    agent_prompt = f"""You are a helpful AI assistant.
Available tools:
{tools_desc}

Previous context:
{memory_str if memory_str else "(No prior context)"}

Think about the question. If it's math, use the calculator tool.
Otherwise, use your knowledge.

Format tool calls as: TOOL: [tool_name] with INPUT: [input]

Question: {question}

Answer:"""

    if debug:
        logger.info(f"[DEBUG] Prompt: {agent_prompt}\n")

    api_key = get_api_key()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": LLM_MODEL,
        "messages": [{"role": "user", "content": agent_prompt}],
        "temperature": LLM_TEMPERATURE,
    }

    try:
        # Debug: Log the request
        logger.info(f"[DEBUG] Calling Groq API...")
        logger.info(f"[DEBUG] URL: {GROQ_API_URL}/chat/completions")
        logger.info(f"[DEBUG] Model: {LLM_MODEL}")
        logger.info(f"[DEBUG] API Key length: {len(api_key)} chars")
        
        response = requests.post(
            f"{GROQ_API_URL}/chat/completions",
            headers=headers,
            json=payload,
            timeout=30,
        )
        response.raise_for_status()
        result = response.json()
        llm_response = result["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        logger.error(f"[ERROR] API Error: {e}")
        # Try to read error response
        try:
            error_data = e.response.json()
            logger.error(f"[ERROR] Groq Response: {error_data}")
        except:
            logger.error(f"[ERROR] Raw Response: {e.response.text if hasattr(e, 'response') else 'No response'}")
        raise

    if debug:
        logger.info(f"[DEBUG] LLM response: {llm_response}\n")

    tool_name, tool_input = parse_tool_call(llm_response)

    if tool_name:
        tool_result = call_tool(tool_name, tool_input)
        final_answer = f"Calculation result: {tool_result}"
        tool_indicator = f"[{tool_name.upper()}]"
    else:
        # Try to retrieve from .md files first
        try:
            from langchain_demo.retrieval import retrieve_relevant_docs
            from langchain_demo.ingest import get_documents
            
            documents = get_documents()
            relevant_docs = retrieve_relevant_docs(question, documents)
            
            if relevant_docs and relevant_docs[0][0] > 0:  # If score > 0 (has relevant content)
                # Found relevant documents - use them
                doc_lines = []
                for score, doc in relevant_docs:
                    content = doc.get('content', '')[:500]  # First 500 chars
                    doc_lines.append(f"📄 From your files:\n{content}")
                
                final_answer = "\n\n---\n\n".join(doc_lines)
                tool_indicator = "[FILES]"
            else:
                # No relevant docs found - use LLM
                final_answer = llm_response
                tool_indicator = "[LLM]"
        except Exception as e:
            logger.warning(f"[WARNING] Retrieval failed: {e}. Using LLM only.")
            final_answer = llm_response
            tool_indicator = "[LLM]"

    return final_answer, tool_indicator


def run_agent_loop(debug: bool = False):
    """Main interactive chat loop."""
    memory = ConversationMemory(buffer_size=3)

    logger.info("[INFO] Chat mode started. Type 'quit' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ["quit", "exit", "q"]:
                logger.info("[INFO] Goodbye!")
                break

            if not user_input:
                continue

            answer, tool_used = answer_with_agent(user_input, memory, debug=debug)

            print(f"\nAssistant ({tool_used}): {answer}\n")

            memory.add_exchange(user_input, answer)

            if debug:
                logger.info(f"[DEBUG] Memory: {len(memory)} exchanges\n")

        except KeyboardInterrupt:
            logger.info("\n[INFO] Interrupted. Goodbye!")
            break
        except Exception as e:
            logger.error(f"[ERROR] {e}")
            print("Error. Please try again.\n")
