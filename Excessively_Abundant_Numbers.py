# An abundant number or excessive number is a positive integer for which the sum of its proper divisors is greater than the number itself.

# The integer 12 is the first abundant number. Its proper divisors are 1, 2, 3, 4 and 6 for a total of 16 (> 12).

# Given a natural number num, write a function that returns true true if num is abundant, false if not.

def abundant_number(num):
    if num < 1:
        return False
    divisor_sum = 1 
    i = 2
    while i * i <= num:
        if num % i == 0:
            divisor_sum += i
            if i != num // i:
                divisor_sum += num // i
        i += 1
    return divisor_sum > num