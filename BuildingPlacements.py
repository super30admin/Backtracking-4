from collections import deque

class Solution:
    def optimalPlacement(self, w: int, h: int, n: int) -> int:

        total = w * h

        # If every cell contains a building,
        # the maximum distance is zero
        if n == total:
            return 0

        # Four possible movement directions
        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        min_distance = float("inf")

        # Calculate the maximum distance from any cell
        # to its nearest building using multi-source BFS
        def bfs(buildings):

            queue = deque()

            # -1 represents an unvisited cell
            dist = [[-1] * w for _ in range(h)]

            # Add all buildings to the queue initially
            for position in buildings:

                r = position // w
                c = position % w

                dist[r][c] = 0
                queue.append((r, c))

            max_distance = 0

            while queue:

                r, c = queue.popleft()

                # Explore all four neighboring cells
                for dr, dc in directions:

                    nr = r + dr
                    nc = c + dc

                    # Check boundaries and visited status
                    if (
                        0 <= nr < h
                        and 0 <= nc < w
                        and dist[nr][nc] == -1
                    ):

                        # Distance from the nearest building
                        dist[nr][nc] = dist[r][c] + 1

                        max_distance = max(
                            max_distance,
                            dist[nr][nc]
                        )

                        queue.append((nr, nc))

            return max_distance

        # Generate all combinations of n building locations
        def backtrack(start, buildings):

            nonlocal min_distance

            # Base case: all buildings have been placed
            if len(buildings) == n:

                distance = bfs(buildings)

                # Minimize the maximum distance
                min_distance = min(
                    min_distance, distance
                )

                return

            # Number of buildings still to be placed
            remaining = n - len(buildings)

            # Only explore positions with enough remaining cells
            for i in range(start, total - remaining + 1):

                # Choose a building location
                buildings.append(i)

                # Explore the remaining placements
                backtrack(i + 1, buildings)

                # Undo the choice
                buildings.pop()

        backtrack(0, [])

        return min_distance


# Time Complexity: O(C(w*h, n) * w * h)
#
# Let N = w * h, the total number of cells.
#
# We choose n building locations from N cells.
# Number of possible placements = C(N, n).
#
# For each placement, multi-source BFS visits
# every cell at most once, taking O(N) time.
#
# Overall: O(C(N, n) * N).
#
# This is a combinatorial search and can be
# expensive for large grids.


# Auxiliary Space Complexity: O(w * h)
#
# Distance matrix: O(w * h).
# BFS queue: O(w * h).
# Backtracking recursion stack: O(n).
# Building locations list: O(n).
#
# Since n <= w * h:
# Overall: O(w * h).