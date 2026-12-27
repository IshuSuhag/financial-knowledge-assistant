import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer


# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_PATH = BASE_DIR / "outputs" / "chunks.json"
EMBEDDINGS_PATH = BASE_DIR / "outputs" / "embeddings.npy"


def generate_document_embeddings():

    # Step 1: Load document chunks
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    print("Total chunks loaded:", len(chunks))

    # Step 2: Extract text from each chunk
    texts = [chunk["text"] for chunk in chunks]

    # Step 3: Load the pretrained model
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Embedding model loaded!")

    # Step 4: Generate embeddings
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    # Step 5: Save embeddings
    np.save(EMBEDDINGS_PATH, embeddings)

    print("\nEmbedding generation completed!")
    print("Total embeddings:", len(embeddings))
    print("Embedding dimensions:", embeddings.shape)
    print("Data type:", embeddings.dtype)
    print("Saved at:", EMBEDDINGS_PATH)


if __name__ == "__main__":
    generate_document_embeddings()