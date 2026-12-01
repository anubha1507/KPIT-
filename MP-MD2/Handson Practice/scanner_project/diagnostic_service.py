class DiagnosticService:
    def __init__(self, scanner):
        self.scanner = scanner

    def runDiagnostics(self):
        print(self.scanner.scan())
