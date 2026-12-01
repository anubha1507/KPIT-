from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass


class PetrolVehicle(Vehicle):
    def start(self):
        print("Petrol engine started")


class ElectricVehicle(Vehicle):
    def start(self):
        print("Electric motor started")


vehicles = [PetrolVehicle(), ElectricVehicle()]

for vehicle in vehicles:
    vehicle.start()
