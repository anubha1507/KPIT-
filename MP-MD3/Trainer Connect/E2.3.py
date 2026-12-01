class EngineScanner:
    def scan(self):
        return "Engine checked"


class BatteryScanner:
    def scan(self):
        return "Battery checked"


class DiagnosticTool:
    def __init__(self, scanner):
        self.scanner = scanner

    def run(self):
        print(self.scanner.scan())


DiagnosticTool(EngineScanner()).run()
DiagnosticTool(BatteryScanner()).run()
