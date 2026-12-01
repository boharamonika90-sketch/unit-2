"""
    15.Write a program to demonstrate the use of 
    break continue and pass statements. 
"""
print("Break Example")
for i in range(1, 6):
    if i == 3:
        break
    print(i)

print("Continue Example")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("Pass Example")
for i in range(1, 6):
    if i == 3:
        pass
    print(i)
