# Calculate the total resistance in series.
number = int(input("How many resistors? "))
total = 0

for i in range(1, number + 1):
    resistance = float(input("Enter R" + str(i) + ": "))
    total = total + resistance

print("Total resistance =", total, "ohm")
