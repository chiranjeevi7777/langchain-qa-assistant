"""Simple ingestion: Store documents as JSON."""

import json
from pathlib import Path
from typing import List
import logging

from langchain_demo.config import get_data_dir, get_db_dir

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_documents(data_dir: Path) -> List[dict]:
    """Load all markdown files from data directory."""
    documents = []
    if not data_dir.exists():
        logger.warning(f"Data directory not found: {data_dir}")
        return documents

    logger.info(f"[INFO] Loading documents from {data_dir}")

    for file_path in sorted(data_dir.glob("*.md")):
        logger.info(f"  → Reading: {file_path.name}")
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            documents.append({"content": content, "source": file_path.name})

    logger.info(f"[INFO] Loaded {len(documents)} documents\n")
    return documents


def build_index() -> None:
    """Build index from documents as simple JSON."""
    logger.info("[INFO] Starting index build...\n")
    
    data_dir = get_data_dir()
    db_dir = get_db_dir()
    db_dir.mkdir(exist_ok=True)
    
    documents = load_documents(data_dir)
    if not documents:
        raise ValueError("No documents found!")
    
    # Store as JSON
    db_file = db_dir / "documents.json"
    with open(db_file, "w") as f:
        json.dump(documents, f, indent=2)
    
    logger.info(f"✅ Indexed {len(documents)} documents to {db_file}\n")


def get_documents() -> List[dict]:
    """Load indexed documents from JSON."""
    db_dir = get_db_dir()
    db_file = db_dir / "documents.json"
    
    if not db_file.exists():
        raise FileNotFoundError(f"Index not found. Run: python app.py index")
    
    with open(db_file, "r") as f:
        return json.load(f)
