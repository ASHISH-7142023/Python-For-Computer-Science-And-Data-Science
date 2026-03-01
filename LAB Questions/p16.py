#random module - very important module 
import random
random.random()
random.randint(6,7) #a<=n<=b
random.randrange(6,12,2) #(int,b,step)-> a<=n<=b 
random.uniform(6,9) #floating(a<n<b)
random.choice(("apple","cherry","orange"))
random.choice("Python") #this method is used for random selection from list,tuple,string- cannot take from set
l=[22,56,89,67,12]
print(id(l))
random.shuffle(l)
print(l)
id(l)
random.seed(7)
random.random()

