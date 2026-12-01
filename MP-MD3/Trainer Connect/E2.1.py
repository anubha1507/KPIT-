class Engine:
    def getStatus(self):
        return "Engine status: Normal"


class ReportPrinter:
    def printReport(self, status):
        print(status)


engine = Engine()
printer = ReportPrinter()
printer.printReport(engine.getStatus())
