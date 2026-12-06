# Calculate equivalent resistance in parallel.
def parallel_resistance(resistors):
    total = 0
    for resistance in resistors:
        total = total + 1 / resistance
    return 1 / total


print(round(parallel_resistance([10, 10]), 2))
print(round(parallel_resistance([100, 200, 300]), 2))
print(round(parallel_resistance([6, 3]), 2))
