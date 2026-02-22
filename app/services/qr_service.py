# 
import cv2
import numpy as np

def read_qr(image):
    """
    Read QR code from an uploaded image (JPEG, PNG, etc.)
    Returns decoded QR text, or empty string if not detected / fails.
    """
    try:
        # Read image bytes
        nparr = np.frombuffer(image.file.read(), np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Initialize QR detector
        detector = cv2.QRCodeDetector()
        data, _, _ = detector.detectAndDecode(img)

        # Return decoded text, or empty string if nothing found
        return data or ""
    except Exception as e:
        # Fail-safe: return empty string if any error occurs
        return ""