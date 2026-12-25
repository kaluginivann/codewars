# Task
# Given an array of strings, reverse them and their order in such a way that their lengths stays the same as the lengths of the original inputs.

# Example:
# Input:  {"I", "like", "big", "butts", "and", "I", "cannot", "lie!"}
# Output: {"!", "eilt", "onn", "acIdn", "ast", "t", "ubgibe", "kilI"}
# Good luck!

def reverse(a):
    lengths = [len(word) for word in a]
    
    combined = ''.join(a)[::-1]
    
    result = []
    pos = 0
    for length in lengths:
        result.append(combined[pos:pos + length])
        pos += length
    
    return result