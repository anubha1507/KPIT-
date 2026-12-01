class VehicleService:
    def checkEngine(self):
        print("Engine checked")

    def printReport(self, report):
        print(report)


# SRP correction: separate the report printer from vehicle checking.
class EngineChecker:
    def checkEngine(self):
        return "Engine checked"


class ReportPrinter:
    def printReport(self, report):
        print(report)


checker = EngineChecker()
printer = ReportPrinter()
printer.printReport(checker.checkEngine())
