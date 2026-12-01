import re


pattern = re.compile(r"Error: (?P<code>P\d{4}) - (?P<status>Active|Stored)")
text = "Error: P0420 - Active"

match = pattern.search(text)

print(match.groupdict())
