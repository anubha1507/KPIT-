from dtc_parser import DtcParser


text = """Error: P0420 - Active - Catalyst efficiency
Error: P0300 - Stored - Random misfire
Invalid record"""

records, rejected = DtcParser().parse(text)

for record in records:
    print(record)

print("Rejected:", rejected)
