import sys
import os

sys.path.append(os.path.abspath("src"))

from sensor_test import test_sensor

test_cases = [
    {
        "name": "T01 - Normal input",
        "data": {
            "sample_id": "TEST-001",
            "timestamp": "2026-01-01T08:00:00Z",
            "sensor": "voltage",
            "value": 42,
            "threshold": 60,
            "status": "open"
        },
        "expected": "NORMAL"
    },
    {
        "name": "T02 - Missing input",
        "data": {
            "sample_id": "TEST-002",
            "timestamp": "2026-01-01T09:00:00Z",
            "sensor": "voltage",
            "value": "",
            "threshold": 60,
            "status": "open"
        },
        "expected": "INVALID"
    },
    {
        "name": "T03 - Constraint violation",
        "data": {
            "sample_id": "TEST-003",
            "timestamp": "2026-01-01T10:00:00Z",
            "sensor": "voltage",
            "value": -10,
            "threshold": 60,
            "status": "open"
        },
        "expected": "INVALID"
    }
]

for case in test_cases:
    result, message = test_sensor(case["data"])

    if result == case["expected"]:
        print(case["name"], "- PASS")
    else:
        print(case["name"], "- FAIL")
        print("Expected:", case["expected"])
        print("Observed:", result)

print("Validation testing completed!")
