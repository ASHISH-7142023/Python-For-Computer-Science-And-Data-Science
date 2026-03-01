def divisible_numbers():
 return [i for i in range(100, 501) if i % 3 == 0 and i % 5 == 0]
# Output:
result = divisible_numbers()
print(f"Total numbers: {len(result)}")
print(f"First 5: {result[:5]}")