
from fastapi import FastAPI
from app.routes.websocket import router
from app.core.redis import check_redis_connection

app = FastAPI(
    title="Uber WebSocket Service",
    description="Real-time communication service",
    version="1.1.0"
)

app.include_router(router)


@app.get("/health")
def health_check():
    redis_status = check_redis_connection()

    return {
        "status": "healthy" if redis_status else "degraded",
        "service": "websocket-service",
        "redis": "connected" if redis_status else "disconnected"
    }
