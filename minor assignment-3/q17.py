def remove_vowels(s):
 return ''.join(c for c in s if c.lower() not in 'aeiou')
# Output:
print(remove_vowels("hello")) # hll
print(remove_vowels("Python")) # Pythn
print(remove_vowels("AEIOU")) # 