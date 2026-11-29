class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        numRows, numCols = len(board), len(board[0])
        visited = [[False for I in range(numCols)] for _ in range(numRows)]

        def dfs(rowIdx, colIdx, wordIdx):
            if wordIdx == len(word):
                return True

            if (rowIdx < 0 or rowIdx >= numRows or
                colIdx < 0 or colIdx >= numCols or
                board[rowIdx][colIdx] != word[wordIdx] or
                visited[rowIdx][colIdx] == True):
                return False
            
            visited[rowIdx][colIdx] = True
            fourDirectionsResult = (
                dfs(rowIdx + 1, colIdx, wordIdx + 1) or
                dfs(rowIdx - 1, colIdx, wordIdx + 1) or
                dfs(rowIdx, colIdx + 1, wordIdx + 1) or
                dfs(rowIdx, colIdx - 1, wordIdx + 1))
            visited[rowIdx][colIdx] = False

            return fourDirectionsResult
        
        for i in range(numRows):
            for j in range(numCols):
                if (dfs(i, j, 0)):
                    return True
            
        return False