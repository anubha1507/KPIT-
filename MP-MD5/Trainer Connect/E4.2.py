import re


text = "Codes: P0420, P0300, C1234"

pattern = r"P\d{4}"
codes = re.findall(pattern, text)

print("Powertrain Codes:", codes)
