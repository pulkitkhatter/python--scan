import pdfplumber
from pdf2image import convert_from_path
from ocr_engine import perform_ocr


def extract_text_from_pdf(file_path):
    pages_text = []

    with pdfplumber.open(file_path) as pdf:
        for page_number, page in enumerate(pdf.pages):
            text = page.extract_text()

            if text and len(text.strip()) > 50:
                pages_text.append(text)
            else:
                # Likely scanned
                images = convert_from_path(file_path, first_page=page_number+1, last_page=page_number+1)
                ocr_text = perform_ocr(images[0])
                pages_text.append(ocr_text)

    return pages_text