
import json
from pathlib import Path

from pdf_processor import extract_text_from_pdf
from text_cleaner import clean_text
from chunker import create_document_chunks


# Define project directories
BASE_DIR = Path(__file__).resolve().parent.parent

PDF_DIR = BASE_DIR / "data" / "pdfs"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)


def process_all_documents():

    all_chunks = []

    pdf_files = list(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found!")
        return

    print("Total PDF files found:", len(pdf_files))

    for pdf_path in pdf_files:

        print("\nProcessing:", pdf_path.name)

        # Step 1: Extract text
        pages = extract_text_from_pdf(pdf_path)

        print("Extracted pages:", len(pages))

        # Step 2: Clean extracted text
        for page in pages:
            page["text"] = clean_text(page["text"])

        # Step 3: Create chunks with metadata
        document_chunks = create_document_chunks(
            pages,
            chunk_size=500,
            overlap=100
        )

        print("Generated chunks:", len(document_chunks))

        all_chunks.extend(document_chunks)

    # Step 4: Save chunks in JSON format
    output_path = OUTPUT_DIR / "chunks.json"

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            all_chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n------------------------------")
    print("PIPELINE COMPLETED")
    print("------------------------------")

    print("Total chunks:", len(all_chunks))
    print("Output saved to:", output_path)


if __name__ == "__main__":
    process_all_documents()
