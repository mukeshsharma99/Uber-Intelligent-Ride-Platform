
from fastapi import FastAPI

from app.routes.routes import router
from app.services.matching_service import initialize_drivers
from app.core.redis import check_redis_connection


app = FastAPI(
    title="Uber Matching Service",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():
    # Initialize driver data
    initialize_drivers()

    # Check Redis connection
    if check_redis_connection():
        print("Redis connected successfully!")
    else:
        print("Redis connection failed!")


app.include_router(router)
