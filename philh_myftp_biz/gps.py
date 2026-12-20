# Copyright (c) 2026 Phil Hunt

__all__ = [
    "Coordinate",
    "fetch",
]

class Coordinate(tuple[float, float]):

    def __new__(
        cls,
        latitude: float,
        longitude: float
    ) -> 'Coordinate':
        return super().__new__(cls, (
            latitude,
            longitude
        ))

    @property
    def latitude(self) -> float:
        return self[0]

    @property
    def longitude(self) -> float:
        return self[1]

    def __sub__(self, other:'Coordinate'):
        from geopy.distance import geodesic
        return geodesic(self, other)

# @dead-code-ignore
def fetch(
    max_age: int = 0,
    timeout: int = 15
) -> Coordinate:
    """pos() -> (latitude, longitude)"""
    from winrt.windows.devices.geolocation import Geolocator, PositionAccuracy
    from datetime import timedelta

    gl = Geolocator()
    gl.desired_accuracy_in_meters = 1
    gl.desired_accuracy = PositionAccuracy.HIGH

    pos = gl.get_geoposition_async_with_age_and_timeout(
        timedelta(seconds=max_age),
        timedelta(seconds=timeout)
    ).get()

    return Coordinate(
        pos.coordinate.point.position.latitude,
        pos.coordinate.point.position.longitude
    )

