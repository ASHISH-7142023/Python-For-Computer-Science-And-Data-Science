def vowel_indices(s):
 return [i for i, c in enumerate(s) if c.lower() in 'aeiou']
# Output:
print(vowel_indices("hello")) # [1, 4]
print(vowel_indices("python")) # [4]
print(vowel_indices("AEIOU")) # [0, 1, 2, 3, 4]