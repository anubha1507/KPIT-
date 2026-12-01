import itertools


codes = [
    ("P0420", "Engine"),
    ("P0300", "Engine"),
    ("C1234", "Battery")
]

groupedCodes = itertools.groupby(codes, key=lambda item: item[1])

for groupName, groupItems in groupedCodes:
    print(groupName, [item[0] for item in groupItems])
