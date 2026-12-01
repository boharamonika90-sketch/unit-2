"""
    18.Write a program to illustrate variable scope 
    using local global and nonlocal variables.
"""
x = 100

def outer():
    y = 20

    def inner():
        nonlocal y
        y = 30
        print("Nonlocal:", y)

    inner()
    print("Outer:", y)

def show():
    x = 50
    print("Local:", x)

show()
print("Global:", x)
outer()
