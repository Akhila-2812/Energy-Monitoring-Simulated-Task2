
# Energy Monitoring System – Task 3: Build Alerts

## Project Overview
This project is part of a VLSI Design Internship.

Task 3 focuses on building an alert-generation system using simulated energy monitoring readings.

## Objective
To identify abnormal simulated electrical readings using predefined thresholds and generate an alert report.

## Technologies Used
- Python
- CSV
- Visual Studio Code

## Input
energy_readings.csv

Contains 24 simulated sensor readings.

## Alert Conditions
- Voltage below 220 V: Low Voltage
- Voltage above 240 V: High Voltage
- Current above 7 A: High Current
- Power factor below 0.85: Low Power Factor
- Power above 1500 W: High Power

## Output
alerts_report.csv

## Validation Results
- Total readings checked: 24
- Total alerts generated: 6
- Low Power Factor alerts: 5
- High Power alerts: 1

## Project Files
- energy_readings.csv
- build_alerts.py
- alerts_report.csv
- assumptions_and_decisions.md
- validation_evidence.txt

## Limitations
This project uses simulated readings and assumed thresholds. It is not connected to real electrical equipment.

## Status
Task 3 – Build Alerts: Completed successfully.
