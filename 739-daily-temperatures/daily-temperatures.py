
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)

        # Initialize answer with zeros
        answer = [0] * n

        # Stack stores indices
        stack = []

        for i in range(n):

            # Find previous days with lower temperatures
            while stack and temperatures[i] > temperatures[stack[-1]]:

                # Get previous day's index
                prev_index = stack.pop()

                # Calculate waiting days
                answer[prev_index] = i - prev_index

            # Store current day's index
            stack.append(i)

        return answer
