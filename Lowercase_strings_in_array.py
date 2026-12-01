# Create a function to lowercase all strings in an array. Non-string items should remain unchanged.

# Example
# ["Red", "Green"] --> ["red", "green"]
# [1, "Green"] --> [1, "green"]

def list_lower_case(lst):
    result = []
    for item in lst:
        result.append(item.lower() if isinstance(item, str) else item)
    return result