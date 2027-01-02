from retriever import load_retrieval_system
from llm_generator import answer_question


# Load retrieval system once
model, index, chunks = load_retrieval_system()


# Get question from user
question = input("\nEnter your financial question: ")


# Generate answer using RAG
result = answer_question(
    question,
    model,
    index,
    chunks,
    top_k=3
)


# Display answer
print("\n========== GENERATED ANSWER ==========")
print(result["answer"])


# Display sources
print("\n========== SOURCES ==========")

for source in result["sources"]:
    print(
        f"Document: {source['document_name']} | "
        f"Page: {source['page_number']}"
    )