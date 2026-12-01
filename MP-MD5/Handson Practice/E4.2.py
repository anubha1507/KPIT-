import re


text = "Codes: P0420 P0300"
print(re.findall(r"P\d{4}", text))
