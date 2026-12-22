nums = [14, 7, 25, 9, 31, 18]

total = 0
mx = nums[0]
mn = nums[0]

for x in nums:
    total += x
    if x > mx:
        mx = x
    if x < mn:
        mn = x

print("Sum:", total)
print("Average:", total / len(nums))
print("Max:", mx)
print("Min:", mn)
