class EngineScanner:
    def scan(self):
        print("Engine scanned")


class DiagnosticTool:
    def __init__(self, scanner):
        self.scanner = scanner

    def run(self):
        self.scanner.scan()


tool = DiagnosticTool(EngineScanner())
tool.run()
