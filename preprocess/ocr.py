# preprocess/ocr.py
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# Optionally set tesseract_cmd for Windows here:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_image(path: str):
    img = Image.open(path)
    return ocr_image_from_pil(img)

def ocr_image_from_pil(img: Image.Image):
    text = pytesseract.image_to_string(img)
    return {
        "text": text,
        "metadata": {}
    }
