distances = [100, 150, 200]

fuelCosts = list(map(lambda distance: distance * 1.2, distances))
longTrips = list(filter(lambda distance: distance >= 150, distances))

print("Fuel Costs:", fuelCosts)
print("Long Trips:", longTrips)
