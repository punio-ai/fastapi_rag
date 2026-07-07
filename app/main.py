from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.api.agents import router as agent_router
from app.api.memory import router as memory_router
from app.api.rag import router as rag_router
from app.api.upload import router as upload_router


app = FastAPI()

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(agent_router)
app.include_router(memory_router)
app.include_router(rag_router)
app.include_router(upload_router)
