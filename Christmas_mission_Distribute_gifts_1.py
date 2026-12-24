# When no more interesting kata can be resolved, I just choose to create the new kata, to solve their own, to enjoy the process --myjinxin2015 said

# Description:
# Christmas is coming soon. Santa Claus is ready for the gift, he will give the gifts to the children. The problem is, the gift of Santa Claus is not enough to give all the children. He must use a reasonable distribution plan, so that each child will get a certain amount of gifts. Your task is to help Santa Claus do the following calculation:

# Each child has a wish (the number of gifts to be obtained). Provides an array of integers wishes representing all the wishes. Like this:

# wishes = [2,4,3,5,6,7]
# If the child's wish is a prime or 1, the child will get what he wants; If not, the number of gifts the child gets is the biggest factor in the number(less than the number itself). The result is a number, which is the total number of gifts to be distributed by Santa Claus. In accordance with the above example, the results should be:

# [2,4,3,5,6,7] --> [2,2,3,5,3,7] --> 2+2+3+5+3+7 = 22
# Note:
# All elements of wishes always be positive integers.
# Some Examples
# distribute_gifts([2,4,3,5,6,7]) == 22

# distribute_gifts([10,10,40,100]) == 80

# distribute_gifts([11,22,33]) == 33


def distribute_gifts(wishes):
    def get_gifts(n):
        if n == 1:
            return 1
        if n % 2 == 0:
            return n // 2 if n > 2 else n
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return n // i
        return n
    
    return sum(get_gifts(wish) for wish in wishes)