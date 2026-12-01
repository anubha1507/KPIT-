class MemoryRepository:
    def getDescription(self, code):
        return "Catalyst system efficiency below threshold"


class DtcService:
    def __init__(self, repository):
        self.repository = repository

    def process(self, code):
        print(code, "-", self.repository.getDescription(code))


DtcService(MemoryRepository()).process("P0420")
