
import csv
import random

random.seed(42)

total_energy = 0

with open("energy_readings.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Reading",
        "Voltage",
        "Current",
        "Power_Factor",
        "Power",
        "Energy"
    ])

    for i in range(1, 25):
        voltage = round(random.uniform(220, 240), 2)
        current = round(random.uniform(1, 8), 2)
        pf = round(random.uniform(0.80, 0.99), 2)

        power = round(voltage * current * pf, 2)
        energy = round(power / 1000, 4)

        total_energy += energy

        writer.writerow([
            i, voltage, current, pf, power, energy
        ])

print("ENERGY MONITORING SYSTEM")
print("Simulated readings generated successfully!")
print("Total readings:", 24)
print("Total energy:", round(total_energy, 4), "kWh")
print("CSV file created successfully!")
