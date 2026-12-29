
import pymupdf


def extract_text_from_pdf(pdf_file):
    """
    Extract text from every page of an uploaded PDF.
    """

    # Read the uploaded PDF
    pdf_bytes = pdf_file.getvalue()

    # Open PDF using PyMuPDF
    document = pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    extracted_text = ""

    # Read each page
    for page_number, page in enumerate(document, start=1):

        page_text = page.get_text()

        extracted_text += (
            f"\n--- Page {page_number} ---\n"
            f"{page_text}\n"
        )

    document.close()

    return extracted_text
