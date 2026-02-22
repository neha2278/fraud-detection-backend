# routes/chatbot.py

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.gemini_service import generate_chatbot_reply

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/api/chatbot")
async def chatbot_api(request: ChatRequest):
    reply = generate_chatbot_reply(request.message)

    return {
        "reply": reply
    }