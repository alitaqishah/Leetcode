
from collections import deque

class Solution:
    def orangesRotting(self, grid):

        m = len(grid)
        n = len(grid[0])

        queue = deque()
        fresh = 0

        # Find all rotten and fresh oranges
        for r in range(m):
            for c in range(n):

                if grid[r][c] == 2:
                    queue.append((r, c))

                elif grid[r][c] == 1:
                    fresh += 1

        # Four directions
        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        minutes = 0

        # Multi-source BFS
        while queue and fresh > 0:

            for _ in range(len(queue)):

                row, col = queue.popleft()

                for dr, dc in directions:

                    new_row = row + dr
                    new_col = col + dc

                    if (0 <= new_row < m and
                        0 <= new_col < n and
                        grid[new_row][new_col] == 1):

                        grid[new_row][new_col] = 2

                        fresh -= 1

                        queue.append((new_row, new_col))

            minutes += 1

        if fresh > 0:
            return -1

        return minutes
