# Introduction to LangChain Chains

A Chain in LangChain is a sequence of calls to language models and other tools.
Chains combine a language model and a prompt template to process input and produce output.

## Common Chain Types

- **LLMChain**: Passes formatted prompt to an LLM, returns response
- **RetrievalQA**: Combines a retriever with an LLM to answer questions based on documents
- **ConversationChain**: Maintains context over multiple turns using memory

## Example Flow

```
User Input
    ↓
Prompt Template (formats question with context)
    ↓
Language Model (generates response)
    ↓
Output Parser (converts model output to structured format)
    ↓
User Output
```

## Prompt Templates

Prompt templates are strings with placeholder variables that get filled at runtime.
They're crucial for instructing the LLM how to behave:

Template: "Answer based on: {context}\nQuestion: {question}"
Runtime: "Answer based on: LangChain is a framework...\nQuestion: What is LangChain?"

Well-designed prompts containing clear instructions and examples dramatically improve
model output quality and consistency.
