from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.ai_chat_service import AIChatService

router = APIRouter()
chat_service = AIChatService()


class ChatRequest(BaseModel):
    message: str
    user_id: str
    user_name: Optional[str] = "사용자"
    user_department: Optional[str] = "편집국"


class ChatResponse(BaseModel):
    answer: str
    tool_calls: list = []
    query: str
    timestamp: str


@router.post("/", response_model=ChatResponse)
async def chat_with_ai(request: ChatRequest):
    result = await chat_service.process_chat(
        user_message=request.message, user_id=request.user_id,
        user_name=request.user_name, user_department=request.user_department)
    return ChatResponse(**result)
