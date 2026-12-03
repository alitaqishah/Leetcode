
import heapq

class Solution:
    def totalCost(self, costs, k, candidates):

        n = len(costs)

        left_heap = [
            (costs[i], i)
            for i in range(min(candidates, n))
        ]

        right_start = max(candidates, n - candidates)

        right_heap = [
            (costs[i], i)
            for i in range(right_start, n)
        ]

        heapq.heapify(left_heap)
        heapq.heapify(right_heap)

        left = candidates
        right = right_start - 1

        total_cost = 0

        for _ in range(k):

            if not left_heap:
                cost, index = heapq.heappop(right_heap)
                total_cost += cost

                if left <= right:
                    heapq.heappush(
                        right_heap,
                        (costs[right], right)
                    )
                    right -= 1

            elif not right_heap:
                cost, index = heapq.heappop(left_heap)
                total_cost += cost

                if left <= right:
                    heapq.heappush(
                        left_heap,
                        (costs[left], left)
                    )
                    left += 1

            elif left_heap[0] <= right_heap[0]:

                cost, index = heapq.heappop(left_heap)
                total_cost += cost

                if left <= right:
                    heapq.heappush(
                        left_heap,
                        (costs[left], left)
                    )
                    left += 1

            else:

                cost, index = heapq.heappop(right_heap)
                total_cost += cost

                if left <= right:
                    heapq.heappush(
                        right_heap,
                        (costs[right], right)
                    )
                    right -= 1

        return total_cost
