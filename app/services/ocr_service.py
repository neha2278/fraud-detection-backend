

def extract_text(image):
    img = Image.open(io.BytesIO(image.file.read()))
    return pytesseract.image_to_string(img)

import pytesseract
from PIL import Image
import io

# ✅ IMPORTANT: Explicit path for Windows
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image):
    try:
        # Read image bytes
        image_bytes = image.file.read()

        # Open image
        img = Image.open(io.BytesIO(image_bytes))

        # OCR
        text = pytesseract.image_to_string(img)

        return text

    except Exception as e:
        # Fail-safe: never crash API
        print("OCR error:", e)
        return ""




import pytesseract
from PIL import Image
import io

# Windows Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_bytes: bytes):
    try:
        img = Image.open(io.BytesIO(image_bytes))
        img = img.convert("L")  # grayscale improves OCR

        text = pytesseract.image_to_string(img)

        return {
            "content": text.strip(),
            "type": "IMAGE"
        }

    except Exception as e:
        print("OCR error:", e)
        return {
            "content": "",
            "type": "IMAGE",
            "error": str(e)
        }