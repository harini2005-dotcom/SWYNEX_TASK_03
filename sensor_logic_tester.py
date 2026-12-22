
import csv
import os
import math

INPUT_FILE = "input/firmware_output.csv"
OUTPUT_FILE = "output/sensor_test_results.csv"

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]


def test_sensor_logic(record):

    # Check for missing fields
    for field in REQUIRED_FIELDS:
        if not record.get(field, "").strip():
            return "ERROR", f"Missing input: {field}"

    # Read sensor value and threshold
    try:
        value = float(record["value"])
        threshold = float(record["threshold"])
    except (ValueError, TypeError):
        return "ERROR", "Invalid numeric input"

    # Check for non-finite values
    if not math.isfinite(value) or not math.isfinite(threshold):
        return "ERROR", "Values must be finite"

    # Check negative values
    if value < 0 or threshold < 0:
        return "ERROR", "Negative values are not allowed"

    # Threshold-based sensor logic
    if value > threshold:
        return "ALERT", "Sensor value exceeds threshold"

    return "NORMAL", "Sensor value is within threshold"


def main():

    os.makedirs("output", exist_ok=True)

    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        raise ValueError("Input file contains no samples")

    results = []

    normal_count = 0
    alert_count = 0
    error_count = 0

    for record in records:

        state, evidence = test_sensor_logic(record)

        result = {
            **record,
            "test_result": state,
            "evidence": evidence
        }

        results.append(result)

        if state == "NORMAL":
            normal_count += 1
        elif state == "ALERT":
            alert_count += 1
        else:
            error_count += 1

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nSWYNEX SENSOR LOGIC TEST REPORT")
    print("--------------------------------")
    print("Total samples:", len(results))
    print("NORMAL:", normal_count)
    print("ALERT:", alert_count)
    print("ERROR:", error_count)
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
