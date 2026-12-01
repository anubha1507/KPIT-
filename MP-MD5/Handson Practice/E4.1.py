import re


dtcCode = "P0420"
print(re.fullmatch(r"P\d{4}", dtcCode) is not None)
