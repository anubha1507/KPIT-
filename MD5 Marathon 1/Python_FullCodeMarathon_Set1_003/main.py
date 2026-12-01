from ADAS_Sensor_Function import (
    build_safety_summary,
    calculate_frame_averages,
    calibrate_sensor_scores,
    find_critical_frames,
    find_weakest_sensor,
    sort_frames_by_reliability,
    transpose_sensor_matrix,
    validate_sensor_matrix,
)


while True:
    try:
        frame_count = int(input("Enter the number of frames: "))
        if frame_count >= 0:
            break
        print("Enter zero or a positive number.")
    except ValueError:
        print("Enter a whole number.")

sensor_matrix = []
for frame_number in range(frame_count):
    frame_input = input(
        "Enter five sensor scores for frame "
        + str(frame_number + 1)
        + ", separated by commas: "
    )
    frame = []

    for value in frame_input.split(","):
        value = value.strip()
        try:
            frame.append(int(value))
        except ValueError:
            frame.append(value)

    sensor_matrix.append(frame)


while True:
    print("\n===== ADAS SENSOR CONFIDENCE MATRIX ANALYZER =====")
    print("1. Validate sensor matrix")
    print("2. Calculate frame-wise average confidence")
    print("3. Find safety-critical frames")
    print("4. Identify weakest sensor channel")
    print("5. Apply calibration offset")
    print("6. Sort frames by reliability")
    print("7. Transpose frame data to sensor-wise data")
    print("8. Build frame safety summary")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()
    if choice == "0":
        print("Program terminates successfully.")
        break
    elif choice in ("1", "2", "3", "4", "5", "6", "7", "8"):
        valid_sensor_matrix = validate_sensor_matrix(sensor_matrix)

        if choice == "1":
            result = valid_sensor_matrix
        else:
            if len(valid_sensor_matrix) != len(sensor_matrix):
                print("Invalid rows are excluded from this operation.")

            if choice == "2":
                result = calculate_frame_averages(valid_sensor_matrix)
            elif choice == "3":
                while True:
                    try:
                        threshold = int(input("Enter the safety threshold: "))
                        break
                    except ValueError:
                        print("Enter a whole-number threshold.")
                result = find_critical_frames(valid_sensor_matrix, threshold)
            elif choice == "4":
                result = find_weakest_sensor(valid_sensor_matrix)
            elif choice == "5":
                while True:
                    try:
                        offset = int(input("Enter the calibration offset: "))
                        break
                    except ValueError:
                        print("Enter a whole-number offset.")
                result = calibrate_sensor_scores(valid_sensor_matrix, offset)
            elif choice == "6":
                result = sort_frames_by_reliability(valid_sensor_matrix)
            elif choice == "7":
                result = transpose_sensor_matrix(valid_sensor_matrix)
            else:
                while True:
                    try:
                        threshold = int(input("Enter the safety threshold: "))
                        break
                    except ValueError:
                        print("Enter a whole-number threshold.")
                result = build_safety_summary(valid_sensor_matrix, threshold)

        print("Result:", result)
    else:
        print("Invalid choice. Please try again.")
