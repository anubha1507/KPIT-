from vehicle_project.electric_vehicle import ElectricVehicle


electricVehicle = ElectricVehicle("Tesla", "Model 3", 2026, 75)
electricVehicle.chargeLevel = 80

print(electricVehicle)
print("Charge Level:", electricVehicle.chargeLevel)
