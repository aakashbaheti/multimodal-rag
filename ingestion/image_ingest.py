from preprocess.ocr import ocr_image

def ingest_image(path: str):
    """
    Ingests a single image file and returns a list with one extracted chunk.
    """
    chunk = ocr_image(path)
    return [chunk]
