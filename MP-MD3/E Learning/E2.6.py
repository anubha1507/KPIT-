from abc import ABC, abstractmethod


class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass


class EngineScanner(Scanner):
    def scan(self):
        return "Engine: OK"


class BatteryScanner(Scanner):
    def scan(self):
        return "Battery: OK"


scanners = [EngineScanner(), BatteryScanner()]

for scanner in scanners:
    print(scanner.scan())
