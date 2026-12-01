from abc import ABC, abstractmethod


class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass


class EngineScanner(Scanner):
    def scan(self):
        return "Engine status: Normal"


class BatteryScanner(Scanner):
    def scan(self):
        return "Battery status: Healthy"


scannerList = [EngineScanner(), BatteryScanner()]

for scanner in scannerList:
    print(scanner.scan())
