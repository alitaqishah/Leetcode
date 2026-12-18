class Solution:
    def countBits(self, n: int) -> list[int]:

        ans = []

        for num in range(n + 1):
            count = 0
            while num > 0:
                count += num & 1
                num >>= 1

            ans.append(count)

        return ans