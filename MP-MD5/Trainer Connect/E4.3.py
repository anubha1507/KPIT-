import re


text = "P0420 P0300 C1234"

pattern = r"P\d{4}"

for match in re.finditer(pattern, text):
    print(match.group(), match.start(), match.end())
