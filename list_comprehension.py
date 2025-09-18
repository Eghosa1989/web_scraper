"""List comprehension = a concise way to create lists in Python.
compact and easier to read than traditional loops.
[expression for singularvalue in iterable if condition]"""

#Traditional loops

doubles = [] #empty list or Array

for x in range(1, 11): #second argument is exclusive
    doubles.append(x * 2)
    
print(doubles)
    
    #loop refactored as list comprehension
doubles = [x * 2 for x in range(1, 11)]

print(doubles)