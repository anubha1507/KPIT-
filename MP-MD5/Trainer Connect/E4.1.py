import re


dtcCode = "P0420"

pattern = r"^P\d{4}$"

print("Valid DTC:", re.match(pattern, dtcCode) is not None)
