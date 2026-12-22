
import csv
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

from sensor_logic_tester import test_sensor_logic

RESULT_FILE = os.path.join(
    PROJECT_ROOT, "validation", "validation_results.csv"
)

base_record = {
    "sample_id": "TEST-001",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "voltage",
    "value": "42",
    "threshold": "60",
    "status": "open"
}

test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal sensor input",
        "record": base_record.copy(),
        "expected": "NORMAL"
    },
    {
        "test_id": "T02",
        "test_case": "Missing sample",
        "record": {},
        "expected": "ERROR"
    },
    {
        "test_id": "T03",
        "test_case": "Out-of-range sensor value",
        "record": {**base_record, "value": "75"},
        "expected": "ALERT"
    },
    {
        "test_id": "T04",
        "test_case": "Negative sensor value",
        "record": {**base_record, "value": "-10"},
        "expected": "ERROR"
    }
]

results = []

print("\nSWYNEX SENSOR LOGIC VALIDATION REPORT")
print("-------------------------------------")

for test in test_cases:

    observed, evidence = test_sensor_logic(test["record"])

    passed = observed == test["expected"]

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence
    })

    print(f"\n{test['test_id']} - {test['test_case']}")
    print("Expected:", test["expected"])
    print("Observed:", observed)
    print("Result:", "PASS" if passed else "FAIL")
    print("Evidence:", evidence)

os.makedirs(os.path.dirname(RESULT_FILE), exist_ok=True)

with open(RESULT_FILE, "w", newline="", encoding="utf-8") as file:
    fields = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)

passed_count = sum(
    result["pass_fail"] == "PASS" for result in results
)

failed_count = len(results) - passed_count

print("\n-------------------------------------")
print("TOTAL TESTS:", len(results))
print("PASSED:", passed_count)
print("FAILED:", failed_count)
print("Validation report saved:", RESULT_FILE)
print(
    "OVERALL RESULT:",
    "ALL TESTS PASSED" if failed_count == 0
    else "SOME TESTS FAILED"
)
