import re


text = "P0420 P0300"
pattern = re.compile(r"P(?P<number>\d{4})")

for match in pattern.finditer(text):
    print(match.group("number"))
