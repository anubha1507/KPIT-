class Vehicle:
    def getStatus(self):
        return "Vehicle status"


# OCP correction: add a new vehicle type without changing existing code.
class ElectricVehicle(Vehicle):
    def getStatus(self):
        return "Electric vehicle status"


vehicle = ElectricVehicle()
print(vehicle.getStatus())
