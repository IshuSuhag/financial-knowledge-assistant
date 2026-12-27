
from sentence_transformers import SentenceTransformer

# Load the pretrained model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Model loaded successfully!")

# Sample financial sentences
sentences = [
    "How can I get a refund for a failed transaction?",
    "What is the process for receiving my money back?",
    "How do I apply for a credit card?"
]

# Generate embeddings
embeddings = model.encode(sentences)

# Display embedding information
print("\nEmbedding generated successfully!")

print("Embedding shape:", embeddings.shape)
print("Number of sentences:", len(sentences))
print("Dimensions per sentence:", embeddings.shape[1])

# Display first embedding
print("\nFirst embedding:")
print(embeddings[0])
