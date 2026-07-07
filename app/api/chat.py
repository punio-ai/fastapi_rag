from fastapi import APIRouter

from app.schemas.chat import ChatRequest
from app.service.chat_service import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

service = ChatService()


@router.post("/")
async def chat(request: ChatRequest):
    return service.generate(request)
