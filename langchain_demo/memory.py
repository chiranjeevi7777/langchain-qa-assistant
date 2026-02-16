"""Simple conversational memory."""

import logging
from typing import List, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ConversationMemory:
    """Simple buffer for storing chat history."""

    def __init__(self, buffer_size: int = 3):
        self.buffer_size = buffer_size
        self.history: List[Tuple[str, str]] = []

    def add_exchange(self, human_message: str, ai_response: str) -> None:
        """Add a human-AI exchange to memory."""
        self.history.append((human_message, ai_response))
        self.history = self.history[-self.buffer_size :]

    def get_history_string(self) -> str:
        """Return memory as a formatted string."""
        if not self.history:
            return ""

        lines = []
        for human_msg, ai_resp in self.history:
            lines.append(f"Human: {human_msg}")
            lines.append(f"Assistant: {ai_resp}")
            lines.append("")

        return "\n".join(lines)

    def get_history_list(self) -> List[Tuple[str, str]]:
        """Return raw history."""
        return self.history.copy()

    def clear(self) -> None:
        """Clear all history."""
        self.history = []

    def __len__(self) -> int:
        """Return number of exchanges."""
        return len(self.history)

    def __repr__(self) -> str:
        return f"ConversationMemory(size={len(self.history)}/{self.buffer_size})"


def format_memory_for_display(memory: ConversationMemory) -> str:
    """Format memory for display."""
    if not memory:
        return "Memory: [empty]"

    lines = ["Memory Buffer:"]
    for i, (human, ai) in enumerate(memory.get_history_list(), 1):
        lines.append(f"  [{i}] You: {human[:50]}...")
        lines.append(f"      Bot: {ai[:50]}...")

    return "\n".join(lines)
