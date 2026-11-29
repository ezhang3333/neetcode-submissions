from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2 ** 31 - 1
        row, col = len(grid), len(grid[0])
        queue = deque()

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 0:
                    queue.append((i, j))

        # [down, up, right, left] technically from a matrix pov
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]    
        while queue:
            curr = queue.popleft()

            for (dx, dy) in directions:
                r = curr[0] + dx
                c = curr[1] + dy

                if (r < 0 or r >= row or
                    c < 0 or c >= col or
                    grid[r][c] != INF):
                    continue
                
                grid[r][c] = grid[curr[0]][curr[1]] + 1
                queue.append((r,c))

