class Vehicle:
    def __init__(self, scanner):
        self.scanner = scanner

    def runDiagnostics(self):
        print(self.scanner.scan())


class EngineScanner:
    def scan(self):
        return "Engine: OK"


class BatteryScanner:
    def scan(self):
        return "Battery: OK"


Vehicle(EngineScanner()).runDiagnostics()
Vehicle(BatteryScanner()).runDiagnostics()
