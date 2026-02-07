from .vehicles import vehicle
class Spot():
    def __init__(self,id,level):
        self.id=id
        self.level=level
        self.allowed_type = None
        self.occupied_vehicle = None

    def setAllowedType(self,allow_type):
        self.allowed_type = allow_type
    
    def canAccomodate(self,vehicle: vehicle) -> bool:
        return self.isFree() and vehicle.type()<=self.allowed_type
    
    def park(self,vehicle):
        self.occupied_vehicle = vehicle
    
    def isFree(self):
        return self.occupied_vehicle == None

    def unpark(self):
        self.occupied_vehicle = None