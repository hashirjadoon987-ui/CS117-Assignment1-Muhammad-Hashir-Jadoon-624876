# Find the output of AND, OR and XOR gates.
a = int(input("Enter A: "))
b = int(input("Enter B: "))

if (a != 0 and a != 1) or (b != 0 and b != 1):
    print("Bits must be 0 or 1")
else:
    if a == 1 and b == 1:
        print("AND = 1")
    else:
        print("AND = 0")

    if a == 1 or b == 1:
        print("OR = 1")
    else:
        print("OR = 0")

    if a != b:
        print("XOR = 1")
    else:
        print("XOR = 0")
