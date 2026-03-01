def binary_to_decimal(binary):
 return int(binary, 2)
def decimal_to_binary(decimal):
 return bin(decimal)[2:]
# Output:
print(binary_to_decimal('1010')) # 10
print(decimal_to_binary(10)) # 1010
print(binary_to_decimal('1111')) # 15