# Memory in Conversational AI

Memory enables an LM application to refer back to previous interactions.
Without memory, each query is treated in isolation, losing conversational context.

## Types of Memory

- **Short-term (Buffer)**: Keep last N exchanges in memory (what we implement)
- **Long-term**: Summarize or store important facting in a database
- **Entity**: Extract and track entity-specific information (who, what, where)
- **Knowledge Graph**: Store relationships between concepts

## Why Memory Matters

User: "What is LangChain?"
Assistant: "LangChain is a framework..."

User: "How does it work?"
Assistant: Without memory, it wouldn't know "it" refers to "LangChain"
          With memory, it knows the full context and can answer properly.

## Implementation

The buffer memory approach stores the last 3 exchanges (human message + AI response)
as a list in memory. After each exchange, we append and trim to size. This approach
is simple, fast, and suitable for short conversations. For production multi-user systems,
use persistent storage (database) instead.
