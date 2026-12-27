
from chunker import chunk_text

sample_text = " ".join(["payment"] * 1200)

chunks = chunk_text(
    sample_text,
    chunk_size=500,
    overlap=100
)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):

    print(f"\nChunk {i}")
    print("Word count:", len(chunk.split()))
    print("First 5 words:", chunk.split()[:5])
    print("Last 5 words:", chunk.split()[-5:])
