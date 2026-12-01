"""
    17.Write a program to demonstrate list dictionary 
    and set comprehensions. 
"""
# List comprehension
squares = [x*x for x in range(1, 6)]
print("List:", squares)

# Dictionary comprehension
square_dict = {x: x*x for x in range(1, 6)}
print("Dictionary:", square_dict)

# Set comprehension
even = {x for x in range(1, 11) if x % 2 == 0}
print("Set:", even)
