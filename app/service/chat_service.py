from app.schemas.chat import ChatRequest


class ChatService:

    def generate(self, request: ChatRequest):

        return {
            "answer": f"{request.prompt}"
        }
