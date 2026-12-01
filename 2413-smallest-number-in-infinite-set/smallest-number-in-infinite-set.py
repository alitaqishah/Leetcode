
import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.current = 1
        self.heap = []
        self.visited = set()

    def popSmallest(self):

        if self.heap:
            smallest = heapq.heappop(self.heap)
            self.visited.remove(smallest)
            return smallest

        smallest = self.current
        self.current += 1

        return smallest

    def addBack(self, num):

        if num < self.current and num not in self.visited:

            heapq.heappush(self.heap, num)
            self.visited.add(num)
