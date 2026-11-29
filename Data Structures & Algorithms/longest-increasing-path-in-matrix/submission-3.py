class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        visited = [[-1] * cols for _ in range(rows)]
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return 0
 
            if visited[i][j] != -1:
                return visited[i][j]
            
            visited[i][j] = 1
            
            for dx, dy in directions:
                newX = i + dx
                newY = j + dy

                if newX >= 0 and newX < rows and newY >= 0 and newY < cols and matrix[newX][newY] > matrix[i][j]:
                    visited[i][j] = max(visited[i][j], 1 + dfs(newX, newY))

            return visited[i][j]
        
        result = 0
        for x in range(rows):
            for y in range(cols):
                result = max(result, dfs(x, y))
            
        print(visited)
        return result