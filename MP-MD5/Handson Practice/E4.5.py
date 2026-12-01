import re


text = "P0420 - Active"
pattern = re.compile(
    r"P(?P<number>\d{4}) - (?P<status>Active|Stored)"
)

match = pattern.search(text)
print(match.groupdict())
