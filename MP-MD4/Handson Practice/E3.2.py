codes = ["P0420", "P0300", "P9999"]

classified = list(map(
    lambda code: "Unknown" if code == "P9999" else "Active",
    codes
))

print("Classified:", classified)
