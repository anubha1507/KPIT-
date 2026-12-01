from EV_Vehicle_Function import (
    analyze_tyre_pressure,
    assess_thermal_safety,
    calculate_readiness_score,
    check_service_status,
    estimate_driving_range,
    recommend_drive_mode,
    update_trip_record,
    validate_vehicle_data,
)


vehicle_data = None

while True:
    print("\n===== EV VEHICLE ANALYZER =====")
    print("1. Validate vehicle data")
    print("2. Estimate driving range")
    print("3. Analyze tyre pressure")
    print("4. Assess thermal safety")
    print("5. Check service status")
    print("6. Calculate readiness score")
    print("7. Recommend drive mode")
    print("8. Update trip record")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()
    if choice == "0":
        print("Program terminates successfully.")
        break
    elif choice in ("1", "2", "3", "4", "5", "6", "7", "8"):
        if vehicle_data is None:
            print("Enter the vehicle details.")
            vehicle_data = {
                "battery": {
                    "soc": float(input("Battery SOC (0-100): ")),
                    "capacity_kwh": float(input("Battery capacity (kWh): ")),
                    "consumption_kwh_100km": float(
                        input("Consumption (kWh per 100 km): ")
                    ),
                },
                "tyres": {
                    "fl": float(input("Front-left tyre pressure (psi): ")),
                    "fr": float(input("Front-right tyre pressure (psi): ")),
                    "rl": float(input("Rear-left tyre pressure (psi): ")),
                    "rr": float(input("Rear-right tyre pressure (psi): ")),
                },
                "thermal": {
                    "coolant_c": float(input("Coolant temperature (C): ")),
                    "battery_c": float(input("Battery temperature (C): ")),
                },
                "maintenance": {
                    "odometer_km": float(input("Odometer (km): ")),
                    "last_service_km": float(input("Last service odometer (km): ")),
                    "service_interval_km": float(input("Service interval (km): ")),
                },
                "diagnostics": {
                    "active_dtcs": int(input("Number of active DTCs: "))
                },
                "trip": {},
            }

        validation = validate_vehicle_data(vehicle_data)
        if choice == "1":
            result = validation
        elif validation["status"] != "VALID":
            print("Invalid vehicle data:", validation)
            continue
        elif choice == "2":
            result = str(estimate_driving_range(vehicle_data)) + " km"
        elif choice == "3":
            result = analyze_tyre_pressure(vehicle_data)
        elif choice == "4":
            result = assess_thermal_safety(vehicle_data)
        elif choice == "5":
            result = check_service_status(vehicle_data)
        elif choice == "6":
            result = calculate_readiness_score(vehicle_data)
        elif choice == "7":
            vehicle_data["readiness"] = {
                "score": calculate_readiness_score(vehicle_data)
            }
            result = recommend_drive_mode(vehicle_data)
        else:
            trip_km = float(input("Trip distance (km): "))
            energy_used_kwh = float(input("Energy used (kWh): "))
            result = update_trip_record(vehicle_data, trip_km, energy_used_kwh)

        print("Result:", result)
    else:
        print("Invalid choice. Please try again.")
