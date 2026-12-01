from abc import ABC, abstractmethod


class Component(ABC):
    @abstractmethod
    def getStatus(self):
        pass


class Engine(Component):
    def getStatus(self):
        return "Engine: OK"


class Battery(Component):
    def getStatus(self):
        return "Battery: OK"
