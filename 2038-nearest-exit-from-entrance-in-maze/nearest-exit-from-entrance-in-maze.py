
from collections import deque

class Solution:
    def nearestExit(self, maze, entrance):

        m = len(maze)
        n = len(maze[0])

        queue = deque()
        queue.append((entrance[0], entrance[1], 0))

        maze[entrance[0]][entrance[1]] = '+'

        directions = [
            (0, 1),   # Right
            (0, -1),  # Left
            (1, 0),   # Down
            (-1, 0)   # Up
        ]

        while queue:

            row, col, steps = queue.popleft()

            for dr, dc in directions:

                new_row = row + dr
                new_col = col + dc

                if (0 <= new_row < m and
                    0 <= new_col < n and
                    maze[new_row][new_col] == '.'):

                    if (new_row == 0 or new_row == m - 1 or
                        new_col == 0 or new_col == n - 1):

                        return steps + 1

                    maze[new_row][new_col] = '+'

                    queue.append((new_row, new_col, steps + 1))

        return -1
