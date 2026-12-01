from abc import ABC, abstractmethod


class DtcReader(ABC):
    @abstractmethod
    def getDescription(self, code):
        pass


class DtcWriter(ABC):
    @abstractmethod
    def save(self, code, description):
        pass
