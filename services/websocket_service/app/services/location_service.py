
import json

from app.core.redis import redis_client


LOCATION_CHANNEL = "driver:locations"


async def publish_driver_location(
    driver_id: str,
    latitude: float,
    longitude: float
):
    location_data = {
        "event": "driver_location",
        "driver_id": driver_id,
        "latitude": latitude,
        "longitude": longitude
    }

    message = json.dumps(location_data)

    await redis_client.publish(
        LOCATION_CHANNEL,
        message
    )

    return location_data
