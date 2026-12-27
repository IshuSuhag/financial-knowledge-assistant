import faiss
import numpy as np


def create_faiss_index(embeddings):

    # Convert embeddings to float32
    embeddings = np.asarray(embeddings, dtype="float32")

    # Normalize document embeddings
    faiss.normalize_L2(embeddings)

    # Get embedding dimensions
    dimension = embeddings.shape[1]

    # Create FAISS index using inner product
    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    print("FAISS index created successfully!")
    print("Total vectors stored:", index.ntotal)

    return index


def retrieve_chunks(question, model, index, chunks, top_k=3):

    # Step 1: Convert question into embedding
    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    # Step 2: Convert to float32
    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    # Step 3: Normalize question embedding
    faiss.normalize_L2(question_embedding)

    # Step 4: Search FAISS index
    scores, indices = index.search(question_embedding, top_k)

    results = []

    # Step 5: Retrieve corresponding chunks
    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        chunk = chunks[idx]

        results.append({
            "document_name": chunk["document_name"],
            "page_number": chunk["page_number"],
            "chunk_number": chunk["chunk_number"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
            "similarity_score": float(score)
        })

    return results


def save_faiss_index(index, index_path):

    faiss.write_index(index, str(index_path))

    print("FAISS index saved successfully!")


def load_faiss_index(index_path):

    index = faiss.read_index(str(index_path))

    print("FAISS index loaded successfully!")

    return index    