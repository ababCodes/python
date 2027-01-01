nums = list(map(float, input("Enter numbers separated by spaces: ").split()))

print("Ascending :", sorted(nums))
print("Descending:", sorted(nums, reverse=True))