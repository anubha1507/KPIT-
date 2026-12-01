codes = ["P0420", "P0300", "P9999"]

def classify(code):
    if code == "P9999":
        return "Unknown"
    return "Active"


classifiedCodes = list(map(classify, codes))

print("Code Classification:", classifiedCodes)
