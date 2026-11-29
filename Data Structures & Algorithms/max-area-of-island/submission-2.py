class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rowLen, colLen = len(grid), len(grid[0])
        maxArea = 0
        visited = [[False for _ in range(colLen)] for _ in range(rowLen)]

        def checkPoint(x, y) -> int:
            # check if coords are in bounds
            # check if we have already visited this node
            # check if the node is land
            if (x < 0 or x >= rowLen or
                y < 0 or y >= colLen or
                visited[x][y] == True or
                grid[x][y] == 0):
                return 0

            visited[x][y] = True

            return 1 + checkPoint(x - 1, y) + checkPoint(x + 1, y) + checkPoint(x, y + 1) + checkPoint(x, y - 1)
        
        for i in range(rowLen):
            for j in range(colLen):
                if visited[i][j] == False and grid[i][j] == 1:
                    print(i, j)
                    maxArea = max(maxArea, checkPoint(i, j))

        return maxArea

    
# n = rows, m = cols

# Space Complexity: O(n * m) if the entier grid is 1s
# Runtime: O(n * m)