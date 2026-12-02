
import heapq

class Solution:
    def maxScore(self, nums1, nums2, k):

        pairs = sorted(
            zip(nums2, nums1),
            reverse=True
        )

        heap = []
        total = 0
        max_score = 0

        for num2, num1 in pairs:

            heapq.heappush(heap, num1)
            total += num1

            if len(heap) > k:
                smallest = heapq.heappop(heap)
                total -= smallest

            if len(heap) == k:
                score = total * num2
                max_score = max(max_score, score)

        return max_score
