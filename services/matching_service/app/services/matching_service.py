from app.core.redis import redis_client


AVAILABLE_DRIVERS_KEY = "available_drivers"
DRIVER_LOCATIONS_KEY = "driver_locations"


def initialize_drivers():
    """
    Add sample drivers to Redis for testing.
    """

    redis_client.delete(AVAILABLE_DRIVERS_KEY)
    redis_client.delete(DRIVER_LOCATIONS_KEY)

    # Driver availability
    redis_client.sadd(
        AVAILABLE_DRIVERS_KEY,
        1,
        2,
    )

    # Driver locations
    # longitude, latitude, driver_id
    redis_client.geoadd(
        DRIVER_LOCATIONS_KEY,
        [
            77.0266,
            28.4595,
            1,
        ],
    )

    redis_client.geoadd(
        DRIVER_LOCATIONS_KEY,
        [
            77.0366,
            28.4695,
            2,
        ],
    )


def update_driver_location(
    driver_id: int,
    latitude: float,
    longitude: float,
):
    """
    Store/update driver's current location.
    """

    redis_client.geoadd(
        DRIVER_LOCATIONS_KEY,
        [
            longitude,
            latitude,
            driver_id,
        ],
    )


def set_driver_available(driver_id: int):
    """
    Mark driver as available.
    """

    redis_client.sadd(
        AVAILABLE_DRIVERS_KEY,
        driver_id,
    )


def set_driver_unavailable(driver_id: int):
    """
    Mark driver as unavailable.
    """

    redis_client.srem(
        AVAILABLE_DRIVERS_KEY,
        driver_id,
    )


def find_driver(
    pickup_lat: float,
    pickup_lng: float,
):
    """
    Find the nearest available driver within 5 km.
    """

    available_drivers = redis_client.smembers(
        AVAILABLE_DRIVERS_KEY
    )

    if not available_drivers:
        return None

    nearby_drivers = redis_client.geosearch(
        DRIVER_LOCATIONS_KEY,
        longitude=pickup_lng,
        latitude=pickup_lat,
        radius=5,
        unit="km",
        withdist=True,
        sort="ASC",
    )

    for driver_id, distance in nearby_drivers:

        if str(driver_id) in available_drivers:
            return {
                "id": int(driver_id),
                "distance": float(distance),
            }

    return None