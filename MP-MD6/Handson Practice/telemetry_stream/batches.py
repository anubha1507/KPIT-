import itertools


def batchRecords(records, batchSize):
    iterator = iter(records)
    while True:
        batch = list(itertools.islice(iterator, batchSize))
        if not batch:
            break
        yield batch
