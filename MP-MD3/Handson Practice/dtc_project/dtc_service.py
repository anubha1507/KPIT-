class DtcService:
    def __init__(self, repository):
        self.repository = repository

    def process(self, code):
        description = self.repository.getDescription(code)
        print(code, "-", description)
        return description
