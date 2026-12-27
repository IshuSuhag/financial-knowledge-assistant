import numpy as np
from pathlib import Path

from vector_store import create_faiss_index, save_faiss_index


BASE_DIR = Path(__file__).resolve().parent.parent

EMBEDDINGS_PATH = BASE_DIR / "outputs" / "embeddings.npy"
INDEX_PATH = BASE_DIR / "outputs" / "financial_index.faiss"


# Load document embeddings
embeddings = np.load(EMBEDDINGS_PATH)

print("Embeddings loaded:", embeddings.shape)


# Create FAISS index
index = create_faiss_index(embeddings)


# Save FAISS index
save_faiss_index(index, INDEX_PATH)