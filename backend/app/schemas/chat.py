from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    user_id: str
    user_name: Optional[str] = "사용자"

class ChatResponse(BaseModel):
    answer: str
    tool_calls: list = []
    query: str
    timestamp: str
