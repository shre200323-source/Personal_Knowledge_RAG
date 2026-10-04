from fastapi import FastAPI,APIRouter
router = APIRouter()
@router.get("/health")
def health_check():
    return {
        "status" : "healthy",
        "message" : "Personal knowledge Assistant API is running"
    }