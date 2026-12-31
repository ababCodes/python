import math

num = float(input("Enter a number: "))

print("Square:", num ** 2)

if num >= 0:
    print("Square root:", math.sqrt(num))
else:
    print("No real square root for a negative number")