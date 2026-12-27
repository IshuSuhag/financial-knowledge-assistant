
import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path):

    extracted_pages = []

    try:
        # Open the PDF document
        doc = pymupdf.open(pdf_path)

        # Get the PDF filename
        filename = Path(pdf_path).name

        # Process each page
        for page_number, page in enumerate(doc, start=1):

            # Extract text from the current page
            text = page.get_text()

            # Skip pages containing no extractable text
            if not text.strip():
                print(f"Warning: Empty page {page_number} in {filename}")
                continue

            # Store extracted text with metadata
            extracted_pages.append({
                "document_name": filename,
                "page_number": page_number,
                "text": text
            })

        doc.close()

    except Exception as e:
        print(f"Error processing {pdf_path}: {e}")

    return extracted_pages
