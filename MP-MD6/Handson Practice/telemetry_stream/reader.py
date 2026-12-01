import re


pattern = re.compile(r"P(?P<number>\d{4})")


def readTelemetry(lines):
    for line in lines:
        match = pattern.search(line)
        if match:
            yield {
                "code": "P" + match.group("number"),
                "message": line
            }
