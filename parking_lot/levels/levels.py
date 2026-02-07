from typing import List, Dict
from .spot import ParkingSpot
from ..vehicles.vehicle_type import VehicleType

class Level:
    def __init__(self, id: int, num_spots: int):
        self._id = id
        self._spots: List[ParkingSpot] = []
        # Initialize spots: distributed for simplicity (e.g., 50% Bike, 40% Car, 10% Truck)
        # For this exercise, let's just make them simple:
        # 1-20: Bike, 20-50: Car, 50+: Truck (example logic, or passed in)
        
        # Simpler approach: passing types or default distribution
        # Let's stagger them for potential testing coverage
        for i in range(1, num_spots + 1):
            if i <= 5:
                type = VehicleType.TRUCK
            elif i <= 15:
                type = VehicleType.BIKE
            else:
                type = VehicleType.CAR
            self._spots.append(ParkingSpot(i, type))

    @property
    def id(self):
        return self._id

    @property
    def spots(self) -> List[ParkingSpot]:
        return self._spots

    def get_available_spots(self) -> List[ParkingSpot]:
        return [spot for spot in self._spots if spot.is_free()]