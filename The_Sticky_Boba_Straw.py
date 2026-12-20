# You are drinking bubble tea, but there's a catch: the tapioca pearls are sticky!

# You are given a starting straw width and a list of bobas representing the sizes of the pearls in your cup. You drink the pearls sequentially from the list (starting at index 0).

# Here are the rules:

# If a boba's size is less than or equal to the current straw width, it passes through successfully.
# Every time a boba successfully passes through, it leaves a sticky residue that reduces the straw's width by 1.
# If a boba's size is strictly greater than the current straw width, it gets stuck! You cannot drink any more bobas.
# Your task is to write a function boba_drunk that returns the total number of bobas you successfully drank before the straw got clogged (or you finished the cup).

# Examples
# Example 1

# boba_drunk(5, [2, 2, 4, 1]) # => 2
# Pearl 1: size 2 <= 5 (Passes! Straw width becomes 4)
# Pearl 2: size 2 <= 4 (Passes! Straw width becomes 3)
# Pearl 3: size 4 > 3 (Stuck!)
# Total drank: 2
# Example 2

# boba_drunk(7, [4, 5, 4]) # => 3
# Pearl 1: size 4 <= 7 (Passes! Straw width becomes 6)
# Pearl 2: size 5 <= 6 (Passes! Straw width becomes 5)
# Pearl 3: size 4 <= 5 (Passes! Straw width becomes 4)
# Total drank: 3
# Notes
# The bobas list can be empty.
# All boba sizes and the initial width are strictly positive integers.


def boba_drunk(width, bobas):
    count = 0
    for boba in bobas:
        if boba <= width:
            count += 1
            width -= 1
        else:
            break
    return count