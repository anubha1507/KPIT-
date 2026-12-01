import itertools


engineCodes = ["P0420", "P0300"]
batteryCodes = ["C1234", "C1235"]

allCodes = itertools.chain(engineCodes, batteryCodes)
print("Combined:", list(allCodes))

print("First Two:", list(itertools.islice(engineCodes, 2)))

print("Cycle:", list(itertools.islice(itertools.cycle(engineCodes), 5)))
