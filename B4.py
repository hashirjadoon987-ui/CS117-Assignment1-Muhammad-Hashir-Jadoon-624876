# Find the longest sequence of decreasing voltages.
voltages = [12.6, 12.5, 12.5, 12.3, 12.1, 11.9, 12.0, 11.8, 11.6, 11.5, 11.5, 11.2]
length = 1
longest = 1
start = voltages[0]
best_start = voltages[0]
best_end = voltages[0]

for i in range(1, len(voltages)):
    if voltages[i] < voltages[i - 1]:
        length = length + 1
    else:
        length = 1
        start = voltages[i]

    if length > longest:
        longest = length
        best_start = start
        best_end = voltages[i]

print("Longest continuous drop:", longest, "minutes")
print("Started at:", best_start, "V")
print("Ended at:", best_end, "V")
