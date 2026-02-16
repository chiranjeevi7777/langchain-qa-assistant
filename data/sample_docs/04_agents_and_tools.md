# Using Agents and Tools in LangChain

An Agent is a language model that can decide whether it needs to use external tools
to answer a question. This differs from a chain, which always follows the same path.

## How Agents Work

1. **Input**: User asks a question
2. **Reasoning**: Agent thinks: "Do I need a calculator? Web search? My knowledge?"
3. **Tool Use**: If yes, calls the appropriate tool with parameters
4. **Observation**: Tool returns result
5. **Iteration**: Agent may call more tools or decide to answer
6. **Output**: Final response to user

## Tools

Tools are functions the agent can call. Examples:
- Calculator: Performs math operations
- Search: Queries the internet
- Database: Retrieves structured data
- Retriever: Fetches relevant documents

## Agent Loop

The agent runs in a loop until it decides it has enough information to respond.
This structure enables flexible problem-solving where the LLM uses tools as needed.

In this project's implementation, the agent falls back to the retrieval chain when
neither calculation nor tool use is needed, creating a hybrid system.
