# Keeps only rows containing five integer scores from 0 to 100.
def validate_sensor_matrix(sensor_matrix):
    valid_frames = []

    if not isinstance(sensor_matrix, list):
        return valid_frames

    for frame in sensor_matrix:
        if not isinstance(frame, list) or len(frame) != 5:
            continue

        valid_frame = True
        for score in frame:
            if type(score) is not int or score < 0 or score > 100:
                valid_frame = False
                break

        if valid_frame:
            valid_frames.append(frame)

    return valid_frames


# Returns each frame's average confidence, rounded to one decimal place.
def calculate_frame_averages(sensor_matrix):
    frame_averages = []

    for frame in sensor_matrix:
        frame_averages.append(round(sum(frame) / len(frame), 1))

    return frame_averages


# Returns frames that have at least one score below the threshold.
def find_critical_frames(sensor_matrix, threshold):
    critical_frames = []

    for frame in sensor_matrix:
        for score in frame:
            if score < threshold:
                critical_frames.append(frame)
                break

    return critical_frames


# Returns the 1-based sensor column with the lowest average, or -1 if empty.
def find_weakest_sensor(sensor_matrix):
    if not sensor_matrix:
        return -1

    sensor_totals = [0, 0, 0, 0, 0]
    for frame in sensor_matrix:
        for sensor_index in range(5):
            sensor_totals[sensor_index] += frame[sensor_index]

    weakest_sensor = 0
    for sensor_index in range(1, 5):
        if sensor_totals[sensor_index] < sensor_totals[weakest_sensor]:
            weakest_sensor = sensor_index

    return weakest_sensor + 1


# Applies an offset with map and lambda, clamping each score between 0 and 100.
def calibrate_sensor_scores(sensor_matrix, offset):
    calibrated_matrix = []

    for frame in sensor_matrix:
        calibrated_frame = list(
            map(lambda score: max(0, min(100, score + offset)), frame)
        )
        calibrated_matrix.append(calibrated_frame)

    return calibrated_matrix


# Sorts frames by average confidence from lowest to highest using a lambda.
def sort_frames_by_reliability(sensor_matrix):
    return sorted(sensor_matrix, key=lambda frame: sum(frame) / len(frame))


# Converts frame-wise rows into five sensor-wise rows.
def transpose_sensor_matrix(sensor_matrix):
    if not sensor_matrix:
        return []

    sensor_rows = []
    for sensor_index in range(5):
        sensor_row = []
        for frame in sensor_matrix:
            sensor_row.append(frame[sensor_index])
        sensor_rows.append(sensor_row)

    return sensor_rows


# Returns each frame's number, minimum, average, and safe/attention status.
def build_safety_summary(sensor_matrix, threshold):
    safety_summary = []

    for frame_number, frame in enumerate(sensor_matrix, start=1):
        minimum_score = min(frame)
        average_score = round(sum(frame) / len(frame), 1)
        status_code = 1 if minimum_score >= threshold else 0
        safety_summary.append(
            [frame_number, minimum_score, average_score, status_code]
        )

    return safety_summary
