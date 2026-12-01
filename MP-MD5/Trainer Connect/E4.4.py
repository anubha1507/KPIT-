import re


text = "Error P0420; Warning P0300"

pattern = r"(?<=Error )P\d{4}"
matches = re.findall(pattern, text)

print("Error Codes:", matches)
