from vehicle_project.electric_vehicle import ElectricVehicle


electricVehicle = ElectricVehicle("Hyundai", "Ioniq 5", 2026, 72)
electricVehicle.chargeLevel = 60

print("Available Range:", electricVehicle.availableRange)
