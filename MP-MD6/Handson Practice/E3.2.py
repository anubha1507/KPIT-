codes = ["P0420", "P0300", "C1234"]

filteredCodes = list(filter(lambda code: code.startswith("P"), codes))

print(filteredCodes)
