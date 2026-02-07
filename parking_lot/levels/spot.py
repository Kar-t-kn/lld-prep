from threading import Lock
from ..vehicles.vehicle import Vehicle
from ..vehicles.vehicle_type import VehicleType

class ParkingSpot:
    def __init__(self, id: int, spot_type: VehicleType):
        self._id = id
        self._type = spot_type
        self._vehicle = None
        self._lock = Lock()

    @property
    def id(self):
        return self._id

    @property
    def type(self):
        return self._type

    def is_free(self) -> bool:
        with self._lock:
            return self._vehicle is None

    def park(self, vehicle: Vehicle) -> bool:
        with self._lock:
            if self._vehicle is not None or vehicle.type != self._type:
                return False
            self._vehicle = vehicle
            return True

    def unpark(self) -> Vehicle:
        with self._lock:
            vehicle = self._vehicle
            self._vehicle = None
            return vehicle

