from fastapi import FastAPI,APIRouter
from app.redis_client import redis_client
from services.rate_limiter import check_rate_limit

router = APIRouter()


@router.get("/redis-test")
def redis_test():
    check_rate_limit("rate-limit",4,60)
    redis_client.set(
        "test_key",
        "Redis is working!",
        ex=60
    )

    value = redis_client.get("test_key")

    return {
        "message": value
    }