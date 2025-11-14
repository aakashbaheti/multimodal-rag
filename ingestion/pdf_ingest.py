import fitz  # pymupdf

def ingest_pdf(path: str):
    doc = fitz.open(path)
    chunks = []
    for page_num, page in enumerate(doc):
        text = page.get_text()
        if text.strip():
            chunks.append({
                "text": text,
                "metadata": {
                    "modality": "pdf",
                    "source_file": path,
                    "page": page_num + 1
                }
            })
    return chunks
