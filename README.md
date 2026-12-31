# SWYNEX – Test Sensor Logic

## Project Overview
This project tests simulated sensor readings using Python and validates sensor input data.

## Sensors Tested
- Voltage
- Current
- Temperature

## Project Structure
- `input/` – Original input datasets and mock JSON
- `src/` – Sensor testing Python program
- `output/` – Generated test results and evidence
- `validation/` – Validation testing program

## Testing Logic
- Values greater than the threshold are marked ALERT.
- Values within the threshold are marked NORMAL.
- Missing or invalid values are marked INVALID.

## Validation Results
Three test cases were successfully executed:

- T01 – Normal input: PASS
- T02 – Missing or empty input: PASS
- T03 – Constraint violation: PASS

Total sensor records tested: 24.

## How to Run

Run the sensor testing program:

`py src/sensor_test.py`

Run the validation program:

`py validation/test_validation.py`

## Output
The generated results are saved in `output/test_results.csv`.

## Assumptions and Limitations
- Sensor readings are simulated.
- Values greater than the configured threshold trigger an ALERT.
- Missing values and negative readings are treated as INVALID.
- Physical sensor hardware was not used.
- Sensor-specific physical units and operating ranges were not independently verified.
