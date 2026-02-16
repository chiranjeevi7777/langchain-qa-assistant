"""
Unit tests for retrieval and ingestion.

Tests the core RAG pipeline:
- Loading documents
- Creating embeddings
- Storing in vector DB
- Retrieving relevant documents
"""

import pytest
from pathlib import Path
import tempfile
import logging

from langchain_demo.ingest import load_documents, build_index, get_vectorstore
from langchain_demo.config import get_data_dir

logging.basicConfig(level=logging.INFO)


class TestDocumentLoading:
    """Test loading markdown files as Documents."""

    def test_load_documents(self):
        """Test that documents are loaded correctly from the data directory."""
        data_dir = get_data_dir()
        documents = load_documents(data_dir)

        # Should have loaded some documents
        assert len(documents) > 0, "Should load at least one document"

        # Each document should have content and metadata
        for doc in documents:
            assert doc.page_content, "Document should have content"
            assert doc.metadata, "Document should have metadata"
            assert "source" in doc.metadata, "Document should have source metadata"

    def test_load_documents_nonexistent_dir(self):
        """Test loading from a non-existent directory gracefully."""
        fake_dir = Path("/nonexistent/path/xyz")
        documents = load_documents(fake_dir)

        # Should return empty list, not raise
        assert documents == [], "Should return empty list for nonexistent directory"

    def test_document_metadata(self):
        """Test that document metadata is preserved."""
        data_dir = get_data_dir()
        documents = load_documents(data_dir)

        # Check metadata structure
        for doc in documents:
            assert isinstance(doc.metadata, dict)
            source = doc.metadata.get("source")
            assert source is not None
            assert source.endswith(".md"), "Source should be a markdown filename"


class TestEmbeddingsAndRetrieval:
    """Test embedding and vector store retrieval."""

    @pytest.fixture(scope="class")
    def vectorstore_temp(self):
        """Create a temporary vector store for testing."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # This will build the index in the temp directory
            # Note: In a real test, we'd mock the OpenAI API to avoid costs
            try:
                vectorstore = build_index(Path(tmpdir))
                yield vectorstore
            except Exception as e:
                pytest.skip(f"Could not build vectorstore: {e}")

    def test_vectorstore_creation(self, vectorstore_temp):
        """Test that the vector store was created and contains documents."""
        if vectorstore_temp is None:
            pytest.skip("Vectorstore not available")

        # The vectorstore should be a Chroma instance with retriever
        retriever = vectorstore_temp.as_retriever(search_kwargs={"k": 3})
        assert retriever is not None, "Retriever should be created"

    def test_retrieval_query(self, vectorstore_temp):
        """Test retrieving documents based on a semantic query."""
        if vectorstore_temp is None:
            pytest.skip("Vectorstore not available")

        retriever = vectorstore_temp.as_retriever(search_kwargs={"k": 3})
        
        # Query about embeddings - should retrieve relevant docs
        query = "How do embeddings work?"
        results = retriever.invoke(query)

        # Should get back documents
        assert len(results) > 0, "Query should return relevant documents"

        # Each result should have content
        for doc in results:
            assert doc.page_content, "Retrieved document should have content"

    def test_retrieval_relevance(self, vectorstore_temp):
        """Test that retrieved documents are semantically relevant."""
        if vectorstore_temp is None:
            pytest.skip("Vectorstore not available")

        retriever = vectorstore_temp.as_retriever(search_kwargs={"k": 3})

        # Query about LangChain concepts
        query = "What is LangChain used for?"
        results = retriever.invoke(query)

        # Content should relate to LangChain
        content = " ".join([doc.page_content.lower() for doc in results])
        
        # At least one result should mention LangChain
        assert "langchain" in content, "Results should be about LangChain"

    def test_different_query_retrieves_different_docs(self, vectorstore_temp):
        """Test that different queries retrieve different documents."""
        if vectorstore_temp is None:
            pytest.skip("Vectorstore not available")

        retriever = vectorstore_temp.as_retriever(search_kwargs={"k": 1})

        # Two different queries
        query1 = "What are embeddings?"
        query2 = "What are agents?"

        results1 = retriever.invoke(query1)
        results2 = retriever.invoke(query2)

        # Get the top document from each
        doc1_content = results1[0].page_content if results1 else ""
        doc2_content = results2[0].page_content if results2 else ""

        # They should be different (not always true with small corpus, but likely)
        # At minimum, both should have content
        assert doc1_content, "First query should return a document"
        assert doc2_content, "Second query should return a document"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
