class DtcProcessor:
    def process(self, code):
        print("Processing", code)


class PriorityDtcProcessor(DtcProcessor):
    def process(self, code):
        print("Priority processing", code)


PriorityDtcProcessor().process("P0300")
