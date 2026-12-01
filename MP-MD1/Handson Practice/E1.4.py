from vehicle_project.electric_vehicle import ElectricVehicle


electricVehicle = ElectricVehicle("BMW", "i4", 2026, 83)

try:
    electricVehicle.chargeLevel = 120
except ValueError as error:
    print("Invalid charge test:", error)

electricVehicle.chargeLevel = 45
print("Valid charge:", electricVehicle.chargeLevel)
