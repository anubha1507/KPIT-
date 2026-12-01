class DtcReader:
    def getDescription(self, code):
        return "DTC description"


class DtcReporter:
    def printReport(self, code, description):
        print(code, "-", description)


reader = DtcReader()
reporter = DtcReporter()
reporter.printReport("P0420", reader.getDescription("P0420"))
