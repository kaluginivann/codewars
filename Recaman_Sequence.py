# Return the nth term of the Recamán's sequence, where

# a(0) = 0

#         a(n-1) - n, if this value is positive
#       /             and not yet in the sequence
# a(n) <
#       \
#         a(n-1) + n, otherwise
# input range: 0 – 30 000

# Numberphile video about Recamán's sequence

def recaman(n):
    if n == 0:
        return 0
    
    current = 0
    seen = {0}
    
    for i in range(1, n + 1):
        candidate = current - i
        
        if candidate > 0 and candidate not in seen:
            current = candidate
        else:
            current = current + i
        
        seen.add(current)
    
    return current