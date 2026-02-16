#!/usr/bin/env python3
"""Check what documents are indexed."""

from langchain_demo.ingest import get_documents

docs = get_documents()
print(f'📚 Found {len(docs)} documents:\n')

for i, doc in enumerate(docs, 1):
    title = doc.get("title", "Untitled")
    content_preview = doc.get("content", "")[:100].replace("\n", " ")
    print(f'{i}. 📄 {title}')
    print(f'   Preview: {content_preview}...\n')

print("=" * 60)
print("Now test retrieval:")
print("=" * 60 + "\n")

from langchain_demo.retrieval import retrieve_relevant_docs

test_questions = [
    "What is LangChain?",
    "Tell me about Flask",
    "How to use requests library?",
    "What is Python?",
]

for question in test_questions:
    print(f"❓ Question: {question}")
    relevant = retrieve_relevant_docs(question, docs)
    if relevant and relevant[0][0] > 0:
        score, doc = relevant[0]
        print(f"   ✅ Found in: {doc.get('title')} (score: {score})")
        print(f"   Content preview: {doc.get('content')[:80]}...\n")
    else:
        print(f"   ❌ No relevant documents found\n")
