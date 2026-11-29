from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        queue = deque()
        minutes = 0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 2:
                    queue.append((i, j))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            levelSize = len(queue)

            for _ in range(levelSize):
                x, y = queue.popleft()

                for (dx, dy) in directions:
                    newX = x + dx
                    newY = y + dy

                    if (newX < 0 or newX >= row or
                        newY < 0 or newY >= col or
                        grid[newX][newY] != 1):
                        continue

                    grid[newX][newY] = 2
                    queue.append((newX, newY))
            if queue:  
                minutes += 1
        
        for n in range(row):
            for m in range(col):
                if grid[n][m] == 1:
                    return -1   

        return minutes