import pandas as pd
#a = pd.Series(index = [3,4,5,6])
# a=pd.Series({10:1,11:2,12:3,13:4})
# print(a)
# grades = pd.Series({"a":12,"b":15,"c":20})
# print(grades)
# b=pd.Series(50,range(7))
# print(grades["b"])
# print(grades.c)

# # statistics of a series

# print(grades.mean())

# print(grades.median())

# print(grades.mode())

# print(grades.sum())

# print(grades.min())

# print(grades.max())

# print(grades.std())

# print(grades.count())

# print(grades.describe())

# print(grades.dtype) #returns u the datatypes of the value of that series

# print(grades.values)

# x = pd.Series(['a','b','c','d'])
# print(x)

# print(x.str.contains('a'))
# print(x.str.upper())

marks = {"a":[4,5,6,7],"b":[1,2,3,4],"c":[9,8,6,2]}
stud_marks = pd.DataFrame(marks,index = ['pfcd','cn','itc','ml'])
print(stud_marks)
print(stud_marks['a'])
print(stud_marks.a)
print(stud_marks.loc["pfcd"])

# statistics for dataframe                                                                                                                                                 

# if we apply statistics for dataframe we will only columns     

print() 







