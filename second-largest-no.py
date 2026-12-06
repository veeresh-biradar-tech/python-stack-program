# Find Second Largest Number In Python

nums= [10, 34, 67, 89, 90, 23, 100, 101]
largest= nums[0]

for i in range(0, len(nums)):
    if nums[i]> largest:
        largest= nums[i]

second_largest= nums[0]
for i in range(0, len(nums)):
    if nums[i]> second_largest and nums[i]< largest:
        second_largest= nums[i]

print(f"First Largest Number = {largest}")
print(f"Second Largest Number = {second_largest}")