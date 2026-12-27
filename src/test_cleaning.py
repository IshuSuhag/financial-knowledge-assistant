
from pdf_processor import extract_text_from_pdf
from text_cleaner import clean_text

pdf_path = "../data/pdfs/rbi_digital_banking_safety.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages[:2]:

    cleaned = clean_text(page["text"])

    print("\nDocument:", page["document_name"])
    print("Page:", page["page_number"])
    print("\nCleaned text:")
    print(cleaned[:1000])

    print("-" * 60)
