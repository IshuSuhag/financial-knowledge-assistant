import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_PATH = BASE_DIR / "outputs" / "chunks.json"

with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
    chunks = json.load(file)

keywords = [
    "upi",
    "failed transaction",
    "transaction failure",
    "reversal",
    "refund",
    "money back"
]

print("Total chunks:", len(chunks))

for chunk in chunks:
    text = chunk["text"].lower()

    matched = [word for word in keywords if word in text]

    if matched:
        print("\n------------------------------")
        print("Document:", chunk["document_name"])
        print("Page:", chunk["page_number"])
        print("Chunk:", chunk["chunk_number"])
        print("Matched keywords:", matched)
        print("Text:", chunk["text"][:700])