# SWYNEX – Test Sensor Logic

## Project Overview
This project tests simulated sensor readings using Python. It checks sensor values against their configured thresholds and validates input data.

## Sensors Tested
- Voltage
- Current
- Temperature

## Project Structure
- `input/` – Input datasets and mock JSON
- `src/` – Sensor testing program
- `output/` – Generated test results
- `validation/` – Validation test program

## Testing Logic
- If the sensor value exceeds the threshold, the result is ALERT.
- If the sensor value is within the threshold, the result is NORMAL.
- Missing or invalid values are marked INVALID.

## Validation Results
Three test cases were executed:

1. T01 – Normal input: PASS
2. T02 – Missing input: PASS
3. T03 – Constraint violation: PASS

Total sensor records tested: 24.

## How to Run

Run the main testing program:

`py src/sensor_test.py`

Run validation tests:

`py validation/test_validation.py`

## Output
The program generates `output/test_results.csv` containing the sensor testing results.

## Assumptions and Limitations
- Sensor readings are simulated, not collected from physical hardware.
- A reading greater than its threshold is treated as ALERT.
- Missing values and negative readings are treated as INVALID.
- Sensor-specific physical units and operating ranges are not independently verified.