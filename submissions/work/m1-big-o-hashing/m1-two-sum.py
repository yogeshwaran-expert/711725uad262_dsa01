def two_sum(nums, target):
    # Return [i, j] with nums[i] + nums[j] == target and i < j.
    seen = {}  # number -> index
    for j, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], j]
        seen[num] = j
    return []


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))