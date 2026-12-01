def applyToList(function):
    return lambda values: list(map(function, values))


classify = lambda code: "Unknown" if code == "P9999" else "Active"
classifyList = applyToList(classify)

print(classifyList(["P0420", "P0300", "P9999"]))
