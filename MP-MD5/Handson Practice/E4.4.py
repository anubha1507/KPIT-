import re


text = "P0420 - Active P0300 - Stored"
pattern = re.compile(r"P\d{4}")

for match in pattern.finditer(text):
    print(match.group(), match.start(), match.end())
