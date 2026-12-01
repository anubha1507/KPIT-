eagerCodes = [code for code in range(1, 6)]
lazyCodes = (code for code in range(1, 6))

print("Eager List:", eagerCodes)
print("Lazy Generator:")
for code in lazyCodes:
    print(code)
