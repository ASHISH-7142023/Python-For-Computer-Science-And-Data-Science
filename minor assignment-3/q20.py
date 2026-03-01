def primes_1_to_100():
 primes = []
 for i in range(2, 101):
     if all(i % j != 0 for j in range(2, int(i**0.5) + 1)):
       primes.append(i)
 return primes
# Output:
primes = primes_1_to_100()
print(f"Total primes: {len(primes)}")
print(f"First 10: {primes[:10]}")