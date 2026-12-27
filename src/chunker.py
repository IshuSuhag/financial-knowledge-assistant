
def chunk_text(text, chunk_size=500, overlap=100):

    words = text.split()

    chunks = []

    # Validate chunking parameters
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size")

    start = 0

    while start < len(words):

        # Calculate the ending position
        end = start + chunk_size

        # Select words for the current chunk
        chunk_words = words[start:end]

        # Convert the selected words into a string
        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        # Move forward while retaining overlap
        start += chunk_size - overlap

    return chunks



def create_document_chunks(pages, chunk_size=500, overlap=100):

    all_chunks = []

    for page in pages:

        # Extract page information
        text = page["text"]
        document_name = page["document_name"]
        page_number = page["page_number"]

        # Divide page text into smaller chunks
        page_chunks = chunk_text(text, chunk_size, overlap)

        # Store each chunk with its source metadata
        for chunk_number, chunk in enumerate(page_chunks, start=1):

            all_chunks.append({
                "chunk_id": f"{document_name}_page{page_number}_chunk{chunk_number}",
                "document_name": document_name,
                "page_number": page_number,
                "chunk_number": chunk_number,
                "text": chunk
            })

    return all_chunks
