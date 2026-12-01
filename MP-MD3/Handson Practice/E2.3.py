class DtcRecord:
    def __init__(self, code, description):
        self.code = code
        self.description = description

    def __repr__(self):
        return f"DtcRecord(code={self.code}, description={self.description})"


record = DtcRecord("P0420", "Catalyst efficiency")
print(record)
