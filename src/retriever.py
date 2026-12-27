import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

from vector_store import load_faiss_index, retrieve_chunks


# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_PATH = BASE_DIR / "outputs" / "chunks.json"
EMBEDDINGS_PATH = BASE_DIR / "outputs" / "embeddings.npy"


def load_retrieval_system():

    # Load document chunks
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    # Load embedding model
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # Build FAISS index
    INDEX_PATH = BASE_DIR / "outputs" / "financial_index.faiss"

    index = load_faiss_index(INDEX_PATH)

    return model, index, chunks


def search_documents(question, model, index, chunks, top_k=3):

    results = retrieve_chunks(
        question,
        model,
        index,
        chunks,
        top_k
    )

    return results


if __name__ == "__main__":

    model, index, chunks = load_retrieval_system()

    question = input("\nEnter your financial question: ")

    results = search_documents(
        question,
        model,
        index,
        chunks,
        top_k=3
    )

    print("\n========== SEARCH RESULTS ==========")

    for i, result in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Document:", result["document_name"])
        print("Page:", result["page_number"])
        print("Chunk:", result["chunk_number"])
        print("Similarity:", round(result["similarity_score"], 4))
        print("Text:", result["text"])

        print("------------------------------------")