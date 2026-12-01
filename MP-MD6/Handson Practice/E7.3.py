from telemetry_stream import readTelemetry, batchRecords


lines = [
    "P0420 - Active",
    "C1234 - Active",
    "P0300 - Stored"
]

records = readTelemetry(lines)

for batch in batchRecords(records, 2):
    print(batch)
