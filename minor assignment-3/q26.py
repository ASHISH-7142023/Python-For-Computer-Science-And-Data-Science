def replace_vowels(s):
 return ''.join('*' if c.lower() in 'aeiou' else c for c in s)
# Output:
print(replace_vowels("hello")) # h*ll*
print(replace_vowels("Python")) # P*th*n
print(replace_vowels("Programming")) # Pr*gr*mm*ng