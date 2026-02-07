from abc import ABC, abstractmethod
from typing import Optional, Tuple
from parking_lot.vehicles.vehicle import Vehicle
from parking_lot.levels.levels import Level
from parking_lot.levels.spot import ParkingSpot

class ParkingStrategy(ABC):
    @abstractmethod
    def find_parking(self, vehicle: Vehicle, levels: list[Level]) -> Optional[Tuple[int, int]]:
        """
        Finds a parking spot for the vehicle.
        Returns a tuple of (level_id, spot_id) if found, else None.
        """
        pass

class NaturalOrderStrategy(ParkingStrategy):
    def find_parking(self, vehicle: Vehicle, levels: list[Level]) -> Optional[Tuple[int, int]]:
        for level in levels:
            for spot in level.spots:
                if spot.is_free() and spot.type == vehicle.type:
                    return (level.id, spot.id)
        return None