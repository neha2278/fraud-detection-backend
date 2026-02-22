from pydantic import BaseModel

class UPIScanRequest(BaseModel):
    upi_id: str