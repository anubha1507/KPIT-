import re


text = "Error: P0420 - Active"
print(re.findall(r"(?<=P)\d{4}", text))
