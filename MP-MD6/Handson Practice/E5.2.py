def codeGenerator():
    for code in ["P0420", "P0300", "C1234"]:
        yield code


for code in codeGenerator():
    print(code)
