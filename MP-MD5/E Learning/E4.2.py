import re


text = "Engine P0420 Battery P0300"
pattern = r"(?<=Engine )P\d{4}"

print(re.findall(pattern, text))
