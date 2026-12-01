import re


dtcCodes = ["P0420", "P0300", "ABC123"]

for code in dtcCodes:
    if re.fullmatch(r"P\d{4}", code):
        print(code, "Valid")
    else:
        print(code, "Invalid")
