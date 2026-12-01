from dtc_project import DtcService, MemoryDtcRepository


repository = MemoryDtcRepository()
service = DtcService(repository)

service.process("P0420")
service.process("P0300")
service.process("P9999")
