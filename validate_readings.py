
import csv

filename = "energy_readings.csv"

valid = True
count = 0
total_energy = 0

with open(filename, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        count += 1

        voltage = float(row["Voltage"])
        current = float(row["Current"])
        pf = float(row["Power_Factor"])
        power = float(row["Power"])
        energy = float(row["Energy"])

        if not (220 <= voltage <= 240):
            valid = False

        if not (1 <= current <= 8):
            valid = False

        if not (0.80 <= pf <= 0.99):
            valid = False

        if abs(power - voltage * current * pf) > 0.02:
            valid = False

        if abs(energy - power / 1000) > 0.00011:
            valid = False

        total_energy += energy

print("ENERGY MONITORING - VALIDATION")
print("--------------------------------")
print("Total readings:", count)
print("Voltage range: Checked")
print("Current range: Checked")
print("Power factor: Checked")
print("Power calculation: Checked")
print("Energy calculation: Checked")

if count == 24 and valid:
    print("VALIDATION RESULT: PASSED")
else:
    print("VALIDATION RESULT: FAILED")

print("Total energy:", round(total_energy, 3), "kWh")
