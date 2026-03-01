def digits_to_words(n):
 words = ['zero','one','two','three','four','five','six','seven','eight','nine']
 return ' '.join(words[int(d)] for d in str(n))
# Output:
print(digits_to_words(85)) # eight five
print(digits_to_words(123)) # one two three
print(digits_to_words(1009)) # one zero zero nine