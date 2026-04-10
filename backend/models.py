# backend/models.py
from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    data_context: Optional[str] = None
    conversation_id: Optional[str] = None