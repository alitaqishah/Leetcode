# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num > pick
#          1 if num < pick
#          0 if num == pick

class Solution:
    def guessNumber(self, n: int) -> int:

        left = 1
        right = n

        while left <= right:

            mid = left + (right - left) // 2

            result = guess(mid)

            if result == 0:
                return mid

            elif result == -1:
                right = mid - 1

            else:
                left = mid + 1