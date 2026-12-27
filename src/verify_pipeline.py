
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

json_path = BASE_DIR / "outputs" / "chunks.json"

with open(json_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks:", len(chunks))

# Check empty chunks
empty_chunks = [
    chunk for chunk in chunks
    if not chunk["text"].strip()
]

print("Empty chunks:", len(empty_chunks))

# Check duplicate chunk content
texts = [chunk["text"].strip() for chunk in chunks]

unique_texts = set(texts)

print("Unique chunks:", len(unique_texts))
print("Duplicate chunks:", len(texts) - len(unique_texts))

# Check metadata
missing_metadata = [
    chunk for chunk in chunks
    if not chunk.get("document_name")
    or not chunk.get("page_number")
    or not chunk.get("chunk_id")
]

print("Chunks with missing metadata:", len(missing_metadata))

# Display sample chunks
print("\nSAMPLE CHUNKS")

for chunk in chunks[:3]:

    print("\nChunk ID:", chunk["chunk_id"])
    print("Document:", chunk["document_name"])
    print("Page:", chunk["page_number"])
    print("Words:", len(chunk["text"].split()))
    print("Text:", chunk["text"][:200])
    print("-" * 50)
