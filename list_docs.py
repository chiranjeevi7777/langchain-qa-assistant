#!/usr/bin/env python3
"""Check documents without emoji."""

from langchain_demo.ingest import get_documents

docs = get_documents()
print(f'Found {len(docs)} documents:\n')

for i, doc in enumerate(docs, 1):
    content = doc.get("content", "")
    title_line = content.split('\n')[0] if content else "Untitled"
    preview = content[:150].replace("\n", " ")
    print(f'{i}. {title_line}')
    print(f'   Preview: {preview}...\n')
