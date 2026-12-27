
from pdf_processor import extract_text_from_pdf

# Path to one sample PDF
pdf_path = "../data/pdfs/rbi_digital_banking_safety.pdf"

# Extract text
pages = extract_text_from_pdf(pdf_path)

# Display results
print("Total extracted pages:", len(pages))

for page in pages[:2]:

    print("\nDocument:", page["document_name"])
    print("Page:", page["page_number"])
    print("Extracted text:")
    print(page["text"][:500])
    print("-" * 50)
print("Total extracted pages:", len(pages))

print("\nFirst page metadata:")
print("Filename:", pages[0]["document_name"])
print("Page number:", pages[0]["page_number"])

print("\nLast page metadata:")
print("Filename:", pages[-1]["document_name"])
print("Page number:", pages[-1]["page_number"])