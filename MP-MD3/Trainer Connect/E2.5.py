from abc import ABC, abstractmethod


class Scanner(ABC):
    @abstractmethod
    def scan(self):
        pass


class EngineScanner(Scanner):
    def scan(self):
        print("Engine status: Normal")


class DiagnosticTool:
    def __init__(self, scanner):
        self.scanner = scanner

    def run(self):
        self.scanner.scan()


DiagnosticTool(EngineScanner()).run()
