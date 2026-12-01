distances = [100, 150, 200]

longTrips = []
for distance in distances:
    if distance >= 150:
        longTrips.append(distance)

print("Imperative Result:", longTrips)
