import numpy as np
# a = np.array([
#     [[1, 2, 3, 4],
#      [5, 6, 7, 8],
#      [9, 10, 11, 12]],

#     [[3, 7, 9, 0],
#      [10, 112, 12, 13],
#      [21, 22, 23, 24]]
# ])
# print(a)
# print(a.shape)
# print(a.size)
# print(a.itemsize)
# # print(a.ndium)
# b = np.array([10,20,30,40])
# print(b.shape)
# import numpy as np 
# a=np.array([[1,2,3,"4"],[5,6,7,8],[9,10,11,12]])
# print(a)
# for row in a:
#     for column in row:
#         print(column,end=" ")
#     print()
# for i in a.flat:
#     print(i,end=" ") 
# # a[0][0][2]
# np.zeros(5)

# np.ones(5)

# np.ones((5,4))

# np.full((3,4),50)

# np.arange(2,11,2)

# np.arange(1,13).reshape(3,4)

# y=np.linspace(0,1,10)
# print(y)

# array([[1. ,2.6,4.2],[5.8,7.4,9. ]])

x = np.array([3,4,5,11],[6,7,8,12],[8,9,10,13])
# y = np.array([[8,9,11,12]])
# z = np.array([[12,13,14,15]])
# x*y
# x*z
# x*5
# x**4
# np.power(x,4)
# x+=5
# print(x)
# y[0]/=2 
x.sum()
x.min()
x.max()
x.mean()
x.std()
x.var()
x.sum(axis=1)
grades = np.grades([[50,60,70],[55,65,75],[75,85,95]])
print(grades)
grades[1][1]
grades[1,1]
grades[1]
# broadcasting --- when we use to multiply 3x2 to 2x3 matrix it shows value Error
# operands can be broadcast together

# rules of broadcast ---

# 1-- Either they must be equal or there must be one 1 between the elements
# ex -- (3x3)*(1,3) -- satisfied and can be broadcasted
# 2 -- 














