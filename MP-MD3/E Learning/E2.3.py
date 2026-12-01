class Vehicle:
    def start(self):
        print("Vehicle started")


class ElectricVehicle(Vehicle):
    def start(self):
        print("Electric motor started")


vehicle = ElectricVehicle()
vehicle.start()
