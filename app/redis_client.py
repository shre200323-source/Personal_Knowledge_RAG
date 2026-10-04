import redis
from services.cache_redis_embeddings import create_cache_index
print("===== CACHE REDIS FILE LOADED =====")

redis_client=redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)
