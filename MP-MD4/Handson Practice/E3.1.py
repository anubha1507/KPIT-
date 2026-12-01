def classifyCode(code):
    if code == "P9999":
        return "Unknown"
    return "Active"


print(classifyCode("P0420"))
print(classifyCode("P9999"))
