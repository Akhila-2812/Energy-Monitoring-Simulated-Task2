
# Assumptions and Decisions

## Project
Energy Monitoring System (Simulated)

## Objective
Generate simulated electrical readings and calculate
power and energy consumption.

## Assumptions

1. The project uses simulated data, not real sensor readings.
2. A total of 24 readings are generated.
3. Voltage ranges from 220 V to 240 V.
4. Current ranges from 1 A to 8 A.
5. Power factor ranges from 0.80 to 0.99.
6. Each reading represents one hour.

## Decisions

1. Python was selected for generating simulated readings.
2. Random values were used to simulate voltage and current.
3. A fixed random seed was used for reproducibility.
4. CSV was selected to store the generated readings.
5. Power is calculated using:

   Power = Voltage × Current × Power Factor

6. Energy is calculated using:

   Energy (kWh) = Power (W) / 1000

## Limitations

1. Readings are simulated and not collected from actual sensors.
2. The model does not represent real-time electricity usage.
3. No actual electrical equipment is connected.
4. Results are intended for demonstration and learning.

## Conclusion

The Python program successfully generated 24 simulated
electrical readings. The validation program confirmed
that the readings satisfy the specified ranges and
calculation checks.
