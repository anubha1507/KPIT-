from dtc_pipeline.pipeline import filterActiveCodes, classifyCodes


codes = ["P0420", "P0300", "P9999"]
activeCodes = filterActiveCodes(codes)
classifiedCodes = classifyCodes(codes)

print("Input:", codes)
print("Active Codes:", activeCodes)
print("Classification:", classifiedCodes)
