from pydantic import BaseModel

class SMSSCanRequest(BaseModel):
    text: str