# How Embeddings and Vector Search Work

Embeddings are numerical representations of text. Each word, phrase, or document
is converted into a vector (list of numbers) that captures its semantic meaning.

## The Process

1. **Text to Embedding**: "The cat sat on the mat" → [-0.2, 0.8, 0.1, ...]

2. **Storage**: Embeddings are stored in a vector database (like ChromaDB or FAISS)
   alongside the original text for retrieval.

3. **Similarity Search**: When you query, your question is also converted to an
   embedding. The database finds embeddings closest to your query using distance
   metrics like cosine similarity.

4. **Retrieval**: The original documents matching your query are returned in order
   of relevance.

## Why It Matters

Traditional keyword search matches exact words. Embeddings match semantic meaning,
so "vehicle" and "car" are recognized as similar even if the exact words don't match.
This is the foundation of retrieval-augmented generation (RAG) systems.

ChromaDB and FAISS are popular open-source vector databases. ChromaDB is easier to
use locally, while FAISS is optimized for very large-scale searches.
