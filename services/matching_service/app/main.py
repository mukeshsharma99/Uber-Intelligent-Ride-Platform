from fastapi import FastAPI

from app.routes.routes import router
from app.services.matching_service import initialize_drivers


app = FastAPI(
    title="Uber Matching Service",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():
    initialize_drivers()


app.include_router(router)