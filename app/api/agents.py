from fastapi import APIRouter


router = APIRouter(
    prefix="/agents",
    tags=["Agents"]
)


@router.get("/")
async def agents():
    return {
        "message": "Agents Message"
    }
