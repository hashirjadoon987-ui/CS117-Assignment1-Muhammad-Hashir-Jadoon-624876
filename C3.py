# Convert a decimal number to binary using division.
def decimal_to_binary(n):
    binary = ""
    if n == 0:
        return "0"
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary
        n = n // 2
    return binary


print(decimal_to_binary(10))
print(decimal_to_binary(25))
print(decimal_to_binary(13))
