codes = iter(["P0420", "P0300", "C1234"])

while True:
    try:
        print(next(codes))
    except StopIteration:
        break
