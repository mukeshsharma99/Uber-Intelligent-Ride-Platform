
from fastapi import FastAPI
from services.websocket_service.app.routes.websocket import router

app = FastAPI(
    title="Uber WebSocket Service",
    description="Real-time communication service",
    version="1.0.0"
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "websocket-service"
    }
