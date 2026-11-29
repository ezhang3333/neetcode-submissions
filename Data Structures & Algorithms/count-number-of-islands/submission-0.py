class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rowLen, colLen = len(grid), len(grid[0])
        visited = [[False for _ in range(colLen)] for _ in range(rowLen)]
        numIslands = 0

        def explore(rowIdx, colIdx):
            if (rowIdx < 0 or rowIdx >= rowLen or colIdx < 0 or colIdx >= colLen):
                return
            
            if (visited[rowIdx][colIdx] == True or grid[rowIdx][colIdx] != "1"):
                return

            visited[rowIdx][colIdx] = True
            explore(rowIdx + 1, colIdx)
            explore(rowIdx - 1, colIdx)
            explore(rowIdx, colIdx + 1)
            explore(rowIdx, colIdx - 1)

            return
        
        for i in range(rowLen):
            for j in range(colLen):
                if grid[i][j] == "1" and visited[i][j] == False:
                    explore(i, j)
                    numIslands += 1
        
        return numIslands
            
