
# Assumptions and Decisions

## Project
Energy Monitoring System (Simulated)

## Task 3
Build Alerts

## 1. Input Data
- Used 24 simulated readings from Task 2.
- Input file: energy_readings.csv
- No external or unlicensed data was used.

## 2. Alert Thresholds
- Low Voltage: Below 220 V
- High Voltage: Above 240 V
- High Current: Above 7 A
- Low Power Factor: Below 0.85
- High Power: Above 1500 W

## 3. Decisions
- Python CSV module was used to read the input data.
- Each reading was checked against the defined thresholds.
- Multiple alerts can be generated for one reading.
- Alerts are stored separately in alerts_report.csv.
- Original simulated readings were not modified.

## 4. Validation
- Total readings checked: 24
- Total alerts generated: 6
- Low Power Factor alerts: 5
- High Power alerts: 1
- CSV report generated successfully.

## 5. Limitations
- The project uses simulated sensor readings.
- Thresholds are assumed for demonstration purposes.
- This is not connected to real electrical hardware.
- Alerts are generated using fixed thresholds.
