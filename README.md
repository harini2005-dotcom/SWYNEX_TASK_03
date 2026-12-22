# SWYNEX Task 03 – Test Sensor Logic

## Project Overview
This project tests simulated sensor monitoring logic using Python and synthetic sensor data. The objective is to identify missing samples, invalid values, and sensor readings that exceed their defined thresholds.

## Input Files
- `input/practice-data.csv` – Original synthetic practice dataset containing 24 sensor records.
- `input/task02_firmware_output.csv` – Output from the previous internship task.

## Sensor Logic
The program checks the required input fields and validates numeric values.

- If a required field is missing, the result is `ERROR`.
- If a sensor value or threshold is negative, the result is `ERROR`.
- If the sensor value exceeds the threshold, the result is `ALERT`.
- If the sensor value is equal to or below the threshold, the result is `NORMAL`.

## Testing Results

| Test | Scenario | Expected | Result |
|---|---|---|---|
| T01 | Normal input | NORMAL | PASS |
| T02 | Missing sample | ERROR | PASS |
| T03 | Out-of-range value | ALERT | PASS |
| T04 | Negative value | ERROR | PASS |

**Validation Summary:**
- Total tests: 4
- Passed: 4
- Failed: 0

## Dataset Processing Results
- Total samples processed: 24
- NORMAL: 11
- ALERT: 13
- ERROR: 0

## Output Files
- `output/sensor_test_results.csv` – Sensor logic processing results.
- `validation/validation_results.csv` – Test validation report.

## Tools Used
- Python
- Visual Studio Code
- CSV files

## How to Run

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Run the sensor logic tester:

```powershell
python src/sensor_logic_tester.py
```

Run validation tests:

```powershell
python validation/test_sensor_logic.py
```

## Assumptions and Limitations
- All input data is fictional and used for practice purposes.
- The threshold comparison is based on the supplied dataset.
- Negative values are treated as invalid.
- No real hardware or physical sensors are connected.
- The project demonstrates simulated sensor logic, not a real-time monitoring system.

## Conclusion
Successfully implemented and tested simulated sensor logic. All four validation cases passed, demonstrating correct handling of normal inputs, missing samples, out-of-range readings, and negative values.