from abc import ABC, abstractmethod


class DtcReader(ABC):
    @abstractmethod
    def getDescription(self, code):
        pass


class DtcService:
    def __init__(self, reader):
        self.reader = reader

    def process(self, code):
        print(code, "-", self.reader.getDescription(code))
