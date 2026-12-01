"""
    16.Write a program to iterate over lists strings and 
    dictionaries using loops. 
"""
# List
numbers = [10, 20, 30]

for x in numbers:
    print(x)

# String
name = "Python"

for ch in name:
    print(ch)

# Dictionary
student = {"name": "Komal", "age": 22}

for key, value in student.items():
    print(key, value)
