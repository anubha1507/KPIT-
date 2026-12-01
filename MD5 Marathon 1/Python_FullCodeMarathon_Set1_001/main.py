from SOC_Function import (
    find_lowest_soc,
    find_highest_soc,
    count_critical_soc,
    count_normal_soc,
    extract_critical_soc,
    count_charging_events
)

# Taking SOC readings from user
while True:
    user_input = input("Enter SOC readings separated by commas: ")

    values = user_input.split(",")
    soc_readings = []
    valid = True

    for num in values:
        num = num.strip()

        if not num.lstrip("-").isdigit():
            valid = False
            print("Invalid SOC value! SOC must be from 0 to 100.")
            break

        num = int(num)

        if num < 0 or num > 100:
            valid = False
            print("Invalid SOC value! SOC must be from 0 to 100.")
            break

        soc_readings.append(num)

    if valid and 1 <= len(soc_readings) <= 10:
        break

    elif valid:
        print("Invalid number of readings! Enter minimum 1 and maximum 10.")

print("SOC Readings:", soc_readings)



# Display menu
while True:
    print("\n===== EV BATTERY SOC ANALYZER =====")
    print("1. Find Lowest SOC")
    print("2. Find Highest SOC")
    print("3. Count Critical Readings")
    print("4. Count Normal Readings")
    print("5. Extract Critical Readings")
    print("6. Count Charging Events")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Lowest SOC:", find_lowest_soc(soc_readings))

    elif choice == "2":
        print("Highest SOC:", find_highest_soc(soc_readings))

    elif choice == "3":
        print("Critical Readings:", count_critical_soc(soc_readings))

    elif choice == "4":
        print("Normal Readings:", count_normal_soc(soc_readings))

    elif choice == "5":
        print("Critical SOC Readings:", extract_critical_soc(soc_readings))

    elif choice == "6":
        print("Charging Events:", count_charging_events(soc_readings))

    elif choice == "0":
        print("Thank you for using EV Battery SOC Analyzer!")
        break

    else:
        print("Invalid choice! Please try again.")
