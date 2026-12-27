import numpy as np
from pathlib import Path

from vector_store import create_faiss_index


# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

EMBEDDINGS_PATH = BASE_DIR / "outputs" / "embeddings.npy"


# Load saved embeddings
embeddings = np.load(EMBEDDINGS_PATH)

print("Embeddings loaded:", embeddings.shape)


# Create FAISS index
index = create_faiss_index(embeddings)


# Test index information
print("\nFAISS index details:")
print("Number of vectors:", index.ntotal)
print("Vector dimensions:", index.d)