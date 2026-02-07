from parkinglot import ParkingLot
from parking_lot.levels.levels import Level
from parking_lot.vehicles.bike import Bike
from parking_lot.vehicles.car import Car
from parking_lot.vehicles.truck import Truck
from parking_lot.parkingManager.parkingManager import ParkingManager
from strategy.strategy import NaturalOrderStrategy

def run_simulation():
    print("Initializing Parking Lot System...")
    
    # 1. Initialize Singleton Parking Lot
    lot = ParkingLot.get_instance()
    
    # 2. Add Levels
    # Level 1: 50 spots
    level1 = Level(1, 50) 
    lot.add_level(level1)
    
    # Level 2: 50 spots
    level2 = Level(2, 50)
    lot.add_level(level2)
    
    print(f"Parking Lot initialized with {len(lot.levels)} levels.")

    # 3. Initialize Manager with Strategy
    strategy = NaturalOrderStrategy()
    manager = ParkingManager(lot, strategy)
    
    # 4. Test Scenarios
    
    # Test 1: Park a Bike
    print("\n--- Test 1: Park a Bike ---")
    bike = Bike("KA-01-HH-1234")
    ticket1 = manager.park_vehicle(bike)
    if ticket1:
        print(f"SUCCESS: Bike parked. Ticket ID: {ticket1.id}")
    else:
        print("FAILED: Could not park bike.")

    # Test 2: Park a Car
    print("\n--- Test 2: Park a Car ---")
    car = Car("MH-12-AB-9999")
    ticket2 = manager.park_vehicle(car)
    if ticket2:
        print(f"SUCCESS: Car parked. Ticket ID: {ticket2.id}")
    else:
        print("FAILED: Could not park car.")

    # Test 3: Park a Truck
    print("\n--- Test 3: Park a Truck ---")
    truck = Truck("DL-04-XX-1111")
    ticket3 = manager.park_vehicle(truck)
    if ticket3:
        print(f"SUCCESS: Truck parked. Ticket ID: {ticket3.id}")
    else:
        print("FAILED: Could not park truck.")

    # Test 4: Unpark the Bike
    print("\n--- Test 4: Unpark the Bike ---")
    if ticket1:
        success = manager.unpark_vehicle(ticket1.id)
        if success:
            print("SUCCESS: Bike unparked.")
        else:
            print("FAILED: Could not unpark bike.")
            
    # Test 5: Unpark invalid ticket
    print("\n--- Test 5: Unpark invalid ticket ---")
    success = manager.unpark_vehicle("invalid_id")
    if not success:
        print("SUCCESS: Correctly handled invalid ticket.")
    else:
        print("FAILED: Wrongly accepted invalid ticket.")

    print("\nSimulation Complete.")

if __name__ == "__main__":
    run_simulation()
