from dtc_pipeline.pipeline import filterActiveCodes


codes = ["P0420", "P0300", "P9999"]
activeCodes = filterActiveCodes(codes)

print("Original:", codes)
print("Active:", activeCodes)
