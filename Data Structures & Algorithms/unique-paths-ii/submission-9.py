class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        if obstacleGrid[0][0] == 1:
            return 0

        ROW, COL = len(obstacleGrid) - 1, len(obstacleGrid[0]) - 1
        cache = {}

        def bfs(i, j):
            if i > ROW or j > COL or obstacleGrid[i][j] == 1:
                return 0
            
            if i == ROW and j == COL:
                return 1
            
            if (i, j) in cache:
                return cache[(i, j)]

            cache[(i, j)] = bfs(i + 1, j) + bfs(i, j + 1)
            return cache[(i, j)]
        
        return bfs(0, 0)