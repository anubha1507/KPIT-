def processCode(code):
    return code.strip()


codes = [" P0420 ", " P0300 ", " C1234 "]
processedCodes = list(map(processCode, codes))

print(processedCodes)
