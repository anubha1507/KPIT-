distances = [100, 150, 200]

longTrips = list(filter(lambda distance: distance >= 150, distances))

print("Functional Result:", longTrips)
