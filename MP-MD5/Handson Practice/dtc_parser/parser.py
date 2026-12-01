import re

from .models import DtcRecord


class DtcParser:
    pattern = re.compile(
        r"(?:Error: )(?P<code>P\d{4})(?= -)(?: - )"
        r"(?P<status>Active|Stored)(?<=Stored|Active) "
        r"- (?P<description>.+)"
    )

    def parse(self, text):
        records = []
        rejected = []

        for line in text.splitlines():
            match = self.pattern.search(line)
            if match:
                records.append(DtcRecord(
                    match.group("code"),
                    match.group("status"),
                    match.group("description")
                ))
            else:
                rejected.append(line)

        return records, rejected
