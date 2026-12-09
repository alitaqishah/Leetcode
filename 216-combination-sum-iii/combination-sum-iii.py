class Solution:
    def combinationSum3(self, k, n):

        result = []
        current = []

        def backtrack(start, remaining):

            # Base case
            if len(current) == k:
                if remaining == 0:
                    result.append(current.copy())
                return

            # Try numbers from start to 9
            for num in range(start, 10):

                # Pruning
                if num > remaining:
                    break

                current.append(num)

                backtrack(num + 1, remaining - num)

                current.pop()

        backtrack(1, n)

        return result