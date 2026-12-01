from vehicle_project import ElectricVehicle


electricVehicle = ElectricVehicle("Ford", "Mustang Mach-E", 2026, 91)
electricVehicle.chargeLevel = 70

print(electricVehicle)
print("Charge:", electricVehicle.chargeLevel, "%")
print("Available range:", electricVehicle.availableRange)
