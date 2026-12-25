
import csv
import os

INPUT_FILE = "energy_readings.csv"
OUTPUT_FILE = "alerts_report.csv"

# Simulated alert thresholds
VOLTAGE_MIN = 220
VOLTAGE_MAX = 240
CURRENT_MAX = 7
POWER_FACTOR_MIN = 0.85
POWER_MAX = 1500

alerts = []
total_readings = 0

print("=" * 45)
print("     ENERGY MONITORING ALERT SYSTEM")
print("=" * 45)

# Check whether input file exists
if not os.path.exists(INPUT_FILE):
    print("ERROR: energy_readings.csv not found!")
    raise SystemExit

try:
    # Read CSV file
    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file, skipinitialspace=True)

        print("\nCSV HEADERS:", reader.fieldnames)

        required_columns = [
            "Reading",
            "Voltage",
            "Current",
            "Power_Factor",
            "Power",
            "Energy"
        ]

        # Validate CSV columns
        if not reader.fieldnames:
            raise ValueError("CSV file is empty.")

        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        if not set(required_columns).issubset(set(reader.fieldnames)):
            raise ValueError("CSV columns are missing.")

        # Check every reading
        for row in reader:

            total_readings += 1

            reading = row["Reading"].strip()
            voltage = float(row["Voltage"])
            current = float(row["Current"])
            power_factor = float(row["Power_Factor"])
            power = float(row["Power"])

            messages = []

            if voltage < VOLTAGE_MIN:
                messages.append("Low Voltage")

            if voltage > VOLTAGE_MAX:
                messages.append("High Voltage")

            if current > CURRENT_MAX:
                messages.append("High Current")

            if power_factor < POWER_FACTOR_MIN:
                messages.append("Low Power Factor")

            if power > POWER_MAX:
                messages.append("High Power")

            # Store generated alerts
            for message in messages:
                alerts.append({
                    "Reading": reading,
                    "Alert": message,
                    "Voltage": voltage,
                    "Current": current,
                    "Power_Factor": power_factor,
                    "Power": power
                })

    # Generate alert report
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "Reading",
            "Alert",
            "Voltage",
            "Current",
            "Power_Factor",
            "Power"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(alerts)

    # Display results
    print("\nVALIDATION SUCCESSFUL")
    print("-" * 45)
    print("Total readings checked:", total_readings)
    print("Total alerts generated:", len(alerts))

    print("\nGENERATED ALERTS")
    print("-" * 45)

    if alerts:
        for alert in alerts:
            print(
                "Reading",
                alert["Reading"],
                ":",
                alert["Alert"]
            )
    else:
        print("No alerts detected.")

    print("\nAlert report saved as:", OUTPUT_FILE)
    print("\nTASK 3 ALERT GENERATION COMPLETED!")

except (ValueError, KeyError, TypeError) as error:
    print("\nERROR:", error)

except Exception as error:
    print("\nUNEXPECTED ERROR:", error)
