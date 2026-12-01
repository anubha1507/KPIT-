class DtcRepository:
    def getDescription(self, code):
        if code == "P0420":
            return "Catalyst efficiency"
        return "Unknown DTC"


class DtcService:
    def __init__(self, repository):
        self.repository = repository

    def process(self, code):
        return self.repository.getDescription(code)


repository = DtcRepository()
service = DtcService(repository)
print(service.process("P0420"))
