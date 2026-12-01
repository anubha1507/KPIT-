codes = ("P0420", "P0300", "P9999")

activeCodes = tuple(code for code in codes if code != "P9999")

print("Original:", codes)
print("Active:", activeCodes)
