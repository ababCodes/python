nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
n = len(nums)

for i in range(n - 1):
    swapped = False
    for j in range(n - 1 - i):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]
            swapped = True
    if not swapped:
        break

print("Ascending :", sorted(nums))
print("Descending:", sorted(nums, reverse=True))  