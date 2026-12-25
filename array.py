n = int(input("How many numbers? "))
arr = []

for i in range(n):
    arr.append(float(input(f"Number {i + 1}: ")))

print("Array:", arr)