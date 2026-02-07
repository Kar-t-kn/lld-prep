import uuid
from datetime import datetime

class Ticket:
    def __init__(self, vehicle_plate: str, level_id: int, spot_id: int):
        self._id = f"{level_id}_{spot_id}_{uuid.uuid4()}"
        self._vehicle_plate = vehicle_plate
        self._level_id = level_id
        self._spot_id = spot_id
        self._entry_time = datetime.now()

    @property
    def id(self):
        return self._id

    @property
    def vehicle_plate(self):
        return self._vehicle_plate

    @property
    def spot_info(self):
        return (self._level_id, self._spot_id)

    @property
    def entry_time(self):
        return self._entry_time
