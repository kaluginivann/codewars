# Task
# You are given a list of numbers, and your job is to return a list with every odd-numbered pair of elements flipped around.

# Example
# [15,6,3,19,4,2,103] becomes [6,15,3,19,2,4,103]

# In this example, the pairs [15,6] and [4,2] have been flipped, because they are pairs 1 and 3.

# Notes
# You will only be given lists with numbers.

def flip_pairs(nums):
    result = nums[:]
    for i in range(0, len(result) - 1, 4):
        result[i], result[i + 1] = result[i + 1], result[i]
    return result