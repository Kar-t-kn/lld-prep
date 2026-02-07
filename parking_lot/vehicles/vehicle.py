from abc import ABC, abstractmethod
from .vehicle_type import VehicleType

class Vehicle(ABC):
    def __init__(self, license_plate: str, vehicle_type: VehicleType):
        self._license_plate = license_plate
        self._type = vehicle_type

    @property
    def license_plate(self):
        return self._license_plate

    @property
    def type(self):
        return self._type