# Time Complexity : O(C(H*W, N) * H*W) (Combinatorial placements of N buildings times BFS for each grid)
# Space Complexity : O(H*W) for the BFS queue and visited matrix
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this :

# Your code here along with comments explaining your approach
# Use DFS and backtracking to generate all possible combinations of N building placements in the grid. Maintain a list of building coordinates and use a start index to avoid duplicate placements.
# Start index will start from next index once the building is placed
# Once all buildings are placed, perform multi-source BFS starting from all building locations simultaneously. 
# Traverse the grid level by level to determine the maximum shortest distance from any cell to its nearest building. 
# Update the global minimum distance after evaluating each placement. Backtrack by removing the last placed building and explore the remaining combinations.
# Finally, return the minimum of all maximum distances.

class Solution:
    def optimalPlacement(self, w:int, h:int, n:int) -> int:
        buildings = []
        self.mindistance = inf
        self.dfs(buildings, w, h, n, 0)
        return self.mindistance

    def dfs(self, buildings, w, h, n, start):
        if n == 0:
            self.mindistance = min(self.mindistance, self.bfs(buildings, w, h))
            return
        for i in range(start, w*h):
            row = i // w
            col = i % w
            #choose
            buildings.append((row,col))
            #explore
            self.dfs(buildings, w, h, n-1, i+1)
            #backtrack
            buildings.pop()


    def bfs(self, buildings, w, h):
        queue = deque(buildings)
        visited = set(buildings)
        distance = -1
        dirs = {(0,1), (1,0), (0,-1), (-1,0)}
        while queue:
            size = len(queue)
            for i in range(size):
                row, col = queue.popleft()
                for dir in dirs:
                    r = row + dir[0]
                    c = col + dir[1]
                    if r >= 0 and r < h and c >= 0 and c < w and (r,c) not in visited:
                        queue.append((r,c))
                        visited.add((r,c))
            distance += 1
        return distance