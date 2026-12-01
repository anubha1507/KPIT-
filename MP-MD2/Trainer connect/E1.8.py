class PetrolVehicle:
    def start(self):
        print("Petrol vehicle started")


class ElectricVehicle:
    def start(self):
        print("Electric vehicle started")


vehicleList = [PetrolVehicle(), ElectricVehicle()]

for vehicle in vehicleList:
    vehicle.start()
