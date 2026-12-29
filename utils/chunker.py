import re


def chunk_text(document_text, chunk_size=1000, overlap=150):
    """
    Divide document text into smaller chunks.
    Preserve the original PDF page numbers.
    """

    pages = re.split(
        r"--- Page (\d+) ---",
        document_text
    )

    chunks = []

    # Process each page
    for i in range(1, len(pages), 2):

        page_number = int(pages[i])
        page_text = pages[i + 1].strip()

        start = 0

        while start < len(page_text):

            end = start + chunk_size

            chunk = page_text[start:end].strip()

            if chunk:
                chunks.append({
                    "page": page_number,
                    "text": chunk
                })

            start += chunk_size - overlap

    return chunks
