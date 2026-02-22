from pydantic import BaseModel

class QRScanRequest(BaseModel):
    text: str