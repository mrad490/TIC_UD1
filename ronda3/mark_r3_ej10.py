#Mark Radnaev
nums = [1, 2, 3, 2, 2, 3, 4, 5]
contador = 0
for numbers in range(len(nums)):
    if nums[numbers] == 2:
        contador = contador + 1

for two in range(contador):
    nums.remove(2)

print(nums)




