from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def calculateRange(self):
        pass


class PetrolVehicle(Vehicle):
    def calculateRange(self):
        return 700


class ElectricVehicle(Vehicle):
    def calculateRange(self):
        return 450


vehicles = [PetrolVehicle(), ElectricVehicle()]

for vehicle in vehicles:
    print(vehicle.calculateRange())
