def calculator(a, b, op):
 operations = {
 '+': a + b,
 '-': a - b,
 '*': a * b,
 '/': a / b if b != 0 else 'Error: Division by zero'
 }
 return operations.get(op, 'Invalid operation')
# Output:
print(calculator(10, 5, '+')) # 15
print(calculator(10, 5, '-')) # 5
print(calculator(10, 5, '*')) # 50
print(calculator(10, 0, '/')) # Error