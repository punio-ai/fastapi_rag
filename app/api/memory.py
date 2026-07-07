from fastapi import APIRouter

router = APIRouter(
    prefix="/memory",
    tags=["Memory"]
)


@router.get("/")
async def memory():
    return {
        "message": "memory message"
    }
