# Write a function that accepts an array of integers, and returns a new array removing all numbers that have duplicates (occuring more than once), in the original order.

# Examples
# [1,2,3,2,4,6,2,6,7] --> [1,3,4,7]
# [1,2,1,2,1,1,2,2]   --> []
# [2,5,6,7,5,2,6]     --> [7]
# In the first example, 2 and 6 are duplicated, so the output will be [1,3,4,7] after removing every 2 and 6.


def remove_duplication(arr: list[int]) -> list[int]:
    counts = {}
    for num in arr:
        counts[num] = counts.get(num, 0) + 1
    return [num for num in arr if counts[num] == 1]