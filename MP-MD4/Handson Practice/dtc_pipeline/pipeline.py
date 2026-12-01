def filterActiveCodes(codes):
    return list(filter(lambda code: code != "P9999", codes))


def classifyCodes(codes):
    return list(map(
        lambda code: "Unknown" if code == "P9999" else "Active",
        codes
    ))
