#!/bin/bash
# Helper script to rebuild the vector store

set -e

echo "=========================================="
echo "LangChain Q&A Assistant - Reindex Script"
echo "=========================================="
echo ""

if [ -z "$OPENAI_API_KEY" ]; then
    echo "❌ Error: OPENAI_API_KEY environment variable not set"
    echo "Please set it and try again:"
    echo "  export OPENAI_API_KEY='sk-your-key-here'"
    exit 1
fi

echo "[INFO] Rebuilding vector store..."
echo ""

# Remove old vectorstore if it exists
if [ -d "vectorstore" ]; then
    echo "[INFO] Removing old vectorstore..."
    rm -rf vectorstore
    echo "  ✓ Removed"
fi

echo ""

# Run the index command
python app.py index

echo ""
echo "=========================================="
echo "✅ Reindex complete!"
echo "=========================================="
