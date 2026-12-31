import csv
import json
import os

INPUT_FILE = "input/practice-data.csv"
MOCK_FILE = "input/mock-input.json"
OUTPUT_FILE = "output/test_results.csv"


def test_sensor(record):
    errors = []

    required_fields = [
        "sample_id",
        "timestamp",
        "sensor",
        "value",
        "threshold",
        "status"
    ]

    for field in required_fields:
        if field not in record or record[field] in ("", None):
            errors.append(f"Missing {field}")

    if errors:
        return "INVALID", "; ".join(errors)

    try:
        value = float(record["value"])
        threshold = float(record["threshold"])
    except (ValueError, TypeError):
        return "INVALID", "Value or threshold is not numeric"

    if record["sensor"] not in ["voltage", "current", "temperature"]:
        return "INVALID", "Unknown sensor type"

    if value < 0 or threshold < 0:
        return "INVALID", "Negative reading or threshold"

    if value > threshold:
        return "ALERT", "Reading exceeds threshold"

    return "NORMAL", "Reading within threshold"


def main():
    os.makedirs("output", exist_ok=True)

    with open(MOCK_FILE, "r") as file:
        records = json.load(file)

    results = []

    for record in records:
        result, message = test_sensor(record)

        results.append({
            "sample_id": record.get("sample_id", ""),
            "sensor": record.get("sensor", ""),
            "value": record.get("value", ""),
            "threshold": record.get("threshold", ""),
            "result": result,
            "message": message
        })

    with open(OUTPUT_FILE, "w", newline="") as file:
        columns = [
            "sample_id", "sensor", "value",
            "threshold", "result", "message"
        ]

        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(results)

    print("Sensor testing completed!")
    print("Total records tested:", len(results))
    print("Results saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()