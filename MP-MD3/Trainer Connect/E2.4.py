from abc import ABC, abstractmethod


class EngineService(ABC):
    @abstractmethod
    def checkEngine(self):
        pass


class BatteryService(ABC):
    @abstractmethod
    def checkBattery(self):
        pass


class VehicleService(EngineService, BatteryService):
    def checkEngine(self):
        print("Engine is working")

    def checkBattery(self):
        print("Battery is working")


service = VehicleService()
service.checkEngine()
service.checkBattery()
