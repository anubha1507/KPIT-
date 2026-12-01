class ScannerDisplay:
    def show(self, result):
        print(result)


class EngineScanner:
    def scan(self):
        return "Engine status: Normal"


class EngineDiagnostic:
    def __init__(self):
        self.scanner = EngineScanner()
        self.display = ScannerDisplay()

    def run(self):
        self.display.show(self.scanner.scan())


EngineDiagnostic().run()
