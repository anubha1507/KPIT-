import itertools


codes = ["P0420", "P0300", "C1234"]
iterator = iter(codes)

firstCopy, secondCopy = itertools.tee(iterator)

print(list(firstCopy))
print(list(secondCopy))
