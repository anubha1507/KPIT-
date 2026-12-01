from .contracts import DtcReader, DtcWriter


class MemoryDtcRepository(DtcReader, DtcWriter):
    def __init__(self):
        self.records = {
            "P0420": "Catalyst system efficiency below threshold",
            "P0300": "Random or multiple cylinder misfire"
        }

    def getDescription(self, code):
        return self.records.get(code, "Unknown DTC")

    def save(self, code, description):
        self.records[code] = description
