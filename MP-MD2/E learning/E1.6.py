from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass


class PetrolVehicle(Vehicle):
    def start(self):
        print("Petrol vehicle started")


class ElectricVehicle(Vehicle):
    def start(self):
        print("Electric vehicle started")


vehicles = [PetrolVehicle(), ElectricVehicle()]

for vehicle in vehicles:
    vehicle.start()
