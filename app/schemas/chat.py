from pydantic import BaseModel


class ChatRequest(BaseModel):
    prompt: str
    provider: str
    temperature: float


class ChatResponse(BaseModel):
    answer: str
