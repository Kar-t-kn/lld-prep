from typing import Optional
from parkinglot import ParkingLot
from strategy.strategy import ParkingStrategy
from ..vehicles.vehicle import Vehicle
from ..ticket.tickets import Ticket

class ParkingManager:
    def __init__(self, parking_lot: ParkingLot, strategy: ParkingStrategy):
        self._parking_lot = parking_lot
        self._strategy = strategy
        self._active_tickets = {} # Map ticket_id -> Ticket

    def park_vehicle(self, vehicle: Vehicle) -> Optional[Ticket]:
        # Simple Retry Mechanism (up to 3 times or loop until full)
        # In a high concurrency environment, we might fail to grab the spot we just found.
        # So we should try finding a spot again.
        
        MAX_RETRIES = 5
        for _ in range(MAX_RETRIES):
            # 1. User Strategy to find spot
            levels = list(self._parking_lot.levels.values())
            spot_info = self._strategy.find_parking(vehicle, levels)
            
            if not spot_info:
                print(f"No parking spot found for {vehicle.type} {vehicle.license_plate}")
                return None

            level_id, spot_id = spot_info
            
            # 2. Occupy the spot
            level = self._parking_lot.get_level(level_id)
            target_spot = next((s for s in level.spots if s.id == spot_id), None)
            
            if target_spot:
                # The park() method is now thread-safe with a lock.
                # If it returns True, we successfully claimed it.
                # If False, someone else grabbed it (or mismatch), so we loop again to find a NEW spot.
                if target_spot.park(vehicle):
                    ticket = Ticket(vehicle.license_plate, level_id, spot_id)
                    self._active_tickets[ticket.id] = ticket
                    print(f"Vehicle {vehicle.license_plate} parked at Level {level_id}, Spot {spot_id}")
                    return ticket
        
        print(f"Failed to park {vehicle.license_plate} after {MAX_RETRIES} attempts (race conditions).")
        return None


    def unpark_vehicle(self, ticket_id: str) -> bool:
        # Atomic pop to prevent race conditions during unparking
        ticket = self._active_tickets.pop(ticket_id, None)
        
        if not ticket:
            print("Invalid or expired ticket.")
            return False
            
        level_id, spot_id = ticket.spot_info
        
        level = self._parking_lot.get_level(level_id)
        if level:
            target_spot = next((s for s in level.spots if s.id == spot_id), None)
            if target_spot:
                vehicle = target_spot.unpark()
                if vehicle:
                    print(f"Vehicle {vehicle.license_plate} unparked from Level {level_id}, Spot {spot_id}")
                    return True
        
        return False

