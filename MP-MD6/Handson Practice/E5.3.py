import itertools


codes = ["P0420", "P0300", "C1234"]

print(list(itertools.islice(codes, 2)))
print(list(itertools.chain(["P0420"], ["C1234"])))
