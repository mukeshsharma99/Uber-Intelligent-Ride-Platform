from fastapi import APIRouter, HTTPException

from app.schema import (
    MatchRequest,
    MatchResponse,
    DriverLocationRequest,
)

from app.services.matching_service import (
    find_driver,
    update_driver_location,
    set_driver_available,
    set_driver_unavailable,
)


router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "matching-service",
    }


@router.post("/drivers/location")
def update_location(request: DriverLocationRequest):

    update_driver_location(
        driver_id=request.driver_id,
        latitude=request.latitude,
        longitude=request.longitude,
    )

    return {
        "driver_id": request.driver_id,
        "message": "Driver location updated successfully",
    }


@router.post("/drivers/{driver_id}/available")
def driver_available(driver_id: int):

    set_driver_available(driver_id)

    return {
        "driver_id": driver_id,
        "status": "AVAILABLE",
    }


@router.post("/drivers/{driver_id}/unavailable")
def driver_unavailable(driver_id: int):

    set_driver_unavailable(driver_id)

    return {
        "driver_id": driver_id,
        "status": "UNAVAILABLE",
    }


@router.post("/match", response_model=MatchResponse)
def match_driver(request: MatchRequest):

    driver = find_driver(
        pickup_lat=request.pickup_lat,
        pickup_lng=request.pickup_lng,
    )

    if not driver:
        raise HTTPException(
            status_code=404,
            detail="No available driver found nearby",
        )

    return {
        "ride_id": request.ride_id,
        "driver_id": driver["id"],
        "message": "Driver matched successfully",
        "distance_km": driver["distance"],
    }