from fastapi import APIRouter


router = APIRouter(
    prefix="/upload",
    tags=["UPLOAD"]
)


@router.get("/")
async def upload():
    return {
        "message": "upload message"
    }
