class DtcRecord:
    def __init__(self, code, status, description):
        self.code = code
        self.status = status
        self.description = description

    def __repr__(self):
        return (
            f"DtcRecord(code={self.code}, status={self.status}, "
            f"description={self.description})"
        )
