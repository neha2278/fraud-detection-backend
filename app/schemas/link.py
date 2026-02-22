from pydantic import BaseModel

class LinkScanRequest(BaseModel):
    url: str