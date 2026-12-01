# Tells us if a value is a number. True and False do not count as numbers here.
def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


# Checks the vehicle details and reports the first incorrect field.
def validate_vehicle_data(vehicle_data):
    if not isinstance(vehicle_data, dict):
        return {"status": "INVALID", "field": "vehicle_data"}

    battery = vehicle_data.get("battery")
    if not isinstance(battery, dict):
        return {"status": "INVALID", "field": "battery"}

    soc = battery.get("soc")
    if not _is_number(soc) or not 0 <= soc <= 100:
        return {"status": "INVALID", "field": "battery.soc"}

    capacity = battery.get("capacity_kwh")
    if not _is_number(capacity) or capacity <= 0:
        return {"status": "INVALID", "field": "battery.capacity_kwh"}

    consumption = battery.get("consumption_kwh_100km")
    if not _is_number(consumption) or consumption <= 0:
        return {"status": "INVALID", "field": "battery.consumption_kwh_100km"}

    tyres = vehicle_data.get("tyres")
    if not isinstance(tyres, dict):
        return {"status": "INVALID", "field": "tyres"}

    for tyre_name in ("fl", "fr", "rl", "rr"):
        pressure = tyres.get(tyre_name)
        if not _is_number(pressure) or pressure <= 0:
            return {"status": "INVALID", "field": "tyres." + tyre_name}

    thermal = vehicle_data.get("thermal")
    if not isinstance(thermal, dict):
        return {"status": "INVALID", "field": "thermal"}

    for temperature_name in ("coolant_c", "battery_c"):
        temperature = thermal.get(temperature_name)
        if not _is_number(temperature) or temperature < 0:
            return {"status": "INVALID", "field": "thermal." + temperature_name}

    maintenance = vehicle_data.get("maintenance")
    if not isinstance(maintenance, dict):
        return {"status": "INVALID", "field": "maintenance"}

    for distance_name in ("odometer_km", "last_service_km", "service_interval_km"):
        distance = maintenance.get(distance_name)
        if not _is_number(distance) or distance < 0:
            return {"status": "INVALID", "field": "maintenance." + distance_name}

    if maintenance["service_interval_km"] == 0:
        return {"status": "INVALID", "field": "maintenance.service_interval_km"}

    diagnostics = vehicle_data.get("diagnostics")
    if not isinstance(diagnostics, dict):
        return {"status": "INVALID", "field": "diagnostics"}

    active_dtcs = diagnostics.get("active_dtcs")
    if not isinstance(active_dtcs, int) or isinstance(active_dtcs, bool):
        return {"status": "INVALID", "field": "diagnostics.active_dtcs"}
    if active_dtcs < 0:
        return {"status": "INVALID", "field": "diagnostics.active_dtcs"}

    if not isinstance(vehicle_data.get("trip"), dict):
        return {"status": "INVALID", "field": "trip"}

    return {"status": "VALID"}


# Estimates how far the vehicle can travel with its current battery charge.
def estimate_driving_range(vehicle_data):
    battery = vehicle_data["battery"]
    distance = battery["soc"] * battery["capacity_kwh"]
    return round(distance / battery["consumption_kwh_100km"], 1)


# Checks the difference between the highest and lowest tyre pressures.
def analyze_tyre_pressure(vehicle_data):
    tyres = vehicle_data["tyres"]
    pressures = [tyres["fl"], tyres["fr"], tyres["rl"], tyres["rr"]]
    spread = max(pressures) - min(pressures)

    if spread <= 3:
        status = "BALANCED"
    else:
        status = "IMBALANCED"

    return {"spread_psi": spread, "status": status}


# Labels the vehicle's temperature as NORMAL, WARNING, or CRITICAL.
def assess_thermal_safety(vehicle_data):
    coolant = vehicle_data["thermal"]["coolant_c"]
    battery = vehicle_data["thermal"]["battery_c"]

    if coolant <= 95 and battery <= 45:
        return "NORMAL"
    elif coolant <= 105 and battery <= 55:
        return "WARNING"
    else:
        return "CRITICAL"


# Finds the distance until the next service and its status.
def check_service_status(vehicle_data):
    maintenance = vehicle_data["maintenance"]
    distance_since_service = (
        maintenance["odometer_km"] - maintenance["last_service_km"]
    )
    km_remaining = maintenance["service_interval_km"] - distance_since_service

    if km_remaining > 1000:
        status = "NOT_DUE"
    elif km_remaining > 0:
        status = "DUE_SOON"
    else:
        status = "OVERDUE"

    return {"km_remaining": km_remaining, "status": status}


# Starts at 100 points and subtracts points for vehicle safety issues.
def calculate_readiness_score(vehicle_data):
    score = 100

    if vehicle_data["battery"]["soc"] < 20:
        score -= 20

    tyres = vehicle_data["tyres"]
    for tyre_name in ("fl", "fr", "rl", "rr"):
        pressure = tyres[tyre_name]
        if pressure < 30 or pressure > 36:
            score -= 5

    thermal_status = assess_thermal_safety(vehicle_data)
    if thermal_status == "WARNING":
        score -= 15
    elif thermal_status == "CRITICAL":
        score -= 35

    if vehicle_data["diagnostics"]["active_dtcs"] > 0:
        score -= 10

    return score


# Chooses a driving mode using the readiness score and battery charge.
def recommend_drive_mode(vehicle_data):
    score = vehicle_data["readiness"]["score"]
    soc = vehicle_data["battery"]["soc"]

    if score <= 50:
        return "DO_NOT_DRIVE"
    elif score < 70 or soc <= 15:
        return "RESTRICTED"
    elif score < 85 or soc < 35:
        return "ECO"
    else:
        return "NORMAL"


# Updates the battery, odometer, and trip details after a journey.
def update_trip_record(vehicle_data, trip_km, energy_used_kwh):
    battery = vehicle_data["battery"]
    energy_percent = energy_used_kwh / battery["capacity_kwh"] * 100
    new_soc = battery["soc"] - energy_percent

    if new_soc < 0:
        new_soc = 0
    elif new_soc > 100:
        new_soc = 100

    battery["soc"] = float(new_soc)
    vehicle_data["maintenance"]["odometer_km"] += trip_km
    vehicle_data["trip"]["distance_km"] = trip_km
    vehicle_data["trip"]["energy_used_kwh"] = energy_used_kwh

    return vehicle_data
