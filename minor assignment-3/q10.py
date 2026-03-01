from itertools import permutations
def unique_permutations(s):
 return {''.join(p) for p in permutations(s)}
# Output:
print(unique_permutations('abc'))
print(unique_permutations('aab'))