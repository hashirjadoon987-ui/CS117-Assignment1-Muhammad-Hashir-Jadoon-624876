# Print current for voltages from 1 to 10 V.
resistance = 10

for voltage in range(1, 11):
    current = voltage / resistance
    print("V =", voltage, "V, I =", current, "A")
