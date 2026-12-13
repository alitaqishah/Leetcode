
class Solution:
    def numTilings(self, n: int) -> int:

        MOD = 10**9 + 7

        if n == 1:
            return 1

        if n == 2:
            return 2

        a = 1  # dp[0]
        b = 1  # dp[1]
        c = 2  # dp[2]

        for i in range(3, n + 1):

            current = (2 * c + a) % MOD

            a = b
            b = c
            c = current

        return c
        
