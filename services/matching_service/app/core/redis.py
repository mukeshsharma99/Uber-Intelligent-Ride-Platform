
import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
)


def check_redis_connection():
    try:
        return redis_client.ping()
    except redis.RedisError as e:
        print(f"Redis connection error: {e}")
        return False
