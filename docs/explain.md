# Explain the project

Imagine a sensor that reads too high when it gets warm. Subtracting one number helps at one temperature, but not at every temperature. FieldZero learns a temperature-dependent correction from generated measurements, then asks whether that correction still helps when conditions change.

## Ten reviewer questions

1. What was physically built? Nothing; the sensor and reference are simulated.
2. What was learned? Polynomial coefficients mapping temperature to sensor bias.
3. Why a small model? The experiment uses a simple response; a neural network would add unnecessary complexity.
4. What is the baseline? Raw readings and a fixed offset learned from the same calibration data.
5. What prevents leakage? Whole-run seed separation and a correction function with no truth/reference inputs.
6. How are settings chosen? Mean RMSE on nominal validation runs only.
7. Does it always help? No; reversing the response makes it worse than raw measurements.
8. Is the temperature flag a safety indicator? No; being in range cannot detect changed sensor behavior.
9. Is 40 ppm a real health threshold? No; it is arbitrary and illustrates event-count errors.
10. What is the next credible experiment? Add measured sensor data, uncertain temperature/reference instruments, and held-out sensor units before making field claims.
