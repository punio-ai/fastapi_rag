from fastapi import APIRouter

from app.service.chat_service import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

service = ChatService()


@router.get("/")
async def chat():
    return service.generate("Hello from ChatService")
