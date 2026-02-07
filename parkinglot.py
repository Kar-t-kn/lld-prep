from threading import Lock
from parking_lot.levels.levels import Level
from typing import Dict, Optional

class ParkingLot:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(ParkingLot, cls).__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self.levels: Dict[int, Level] = {}
        self._initialized = True

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls()
        return cls._instance

    def add_level(self, level: Level):
        self.levels[level.id] = level
    
    def get_level(self, level_id: int) -> Optional[Level]:
        return self.levels.get(level_id)
    
    # Core logic is delegated to the spot usually, but the lot can act as a facade
    # However, 'park' usually implies the manager finding a spot. 
    # The Lot itself is just a container of levels in this design.
