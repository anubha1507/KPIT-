from abc import ABC, abstractmethod


class VehicleInterface(ABC):
    @abstractmethod
    def start(self):
        pass


class Car(VehicleInterface):
    def start(self):
        print("Car started")


car = Car()
car.start()
