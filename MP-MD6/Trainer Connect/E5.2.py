def vehicleCodeGenerator():
    yield "P0420"
    yield "P0300"
    yield "C1234"


for code in vehicleCodeGenerator():
    print(code)
