import string
def remove_punctuation(s):
 return s.translate(str.maketrans('', '', string.punctuation))
# Output:
print(remove_punctuation("Hello, world!")) # Hello world
print(remove_punctuation("What's your name?")) # Whats your name