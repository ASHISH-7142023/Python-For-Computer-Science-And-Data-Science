# [1,2,3].isdisjoint([2,3,4]) #--attribute error
{1,2,3}.isdisjoint({2,3,4})


#mutable mathematical operation in set
a = {1,2,3,4}
a.update({4,5,6})
a.update(range(15))
print(a)

a|= {50,51}
print(a)

a.intersection_update({10,11,21,22})
print(a)

a.difference_update({10,11,21,22})
print(a)

a.symmetric_difference_update({10,11,21,22})
print(a)

a.add(110)
print(a)

a.remove(10)
print(a)

a.discard(21)
print(a)

a.pop()
print(a)

a.clear()
print(a)

a
print(a)

a=set(i**2 if i%2!=0 else i**3 for i in range(14))
print(a)

a=set(i**2 for i in range (10)if i%2==0)
print(a)















