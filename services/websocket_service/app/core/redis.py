
import redis
import os

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)


def check_redis_connection():
    try:
        return redis_client.ping()
    except redis.RedisError as error:
        print(f"Redis connection failed: {error}")
        return False
