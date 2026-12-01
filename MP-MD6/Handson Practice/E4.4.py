import re


text = "P0420 P0300 C1234"
pattern = re.compile(r"P\d{4}")

print([match.group() for match in pattern.finditer(text)])
