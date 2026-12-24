
class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:

        # Sort balloons by ending point
        points.sort(key=lambda x: x[1])

        # First arrow bursts the first balloon
        arrows = 1

        # Store where the previous arrow was shot
        prev_end = points[0][1]

        for i in range(1, len(points)):

            # If balloon starts after previous arrow
            if points[i][0] > prev_end:

                # We need another arrow
                arrows += 1

                # Shoot it at this balloon's endpoint
                prev_end = points[i][1]

        return arrows
