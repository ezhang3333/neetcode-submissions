class Solution:
    def totalNQueens(self, n: int) -> int:
        board = [["."] * n for _ in range(n)]
        seenBoards = set()

        col = set()
        posDiag = set()
        negDiag = set()

        def dfs(r):
            if r == n:
                resString = ""
                for rowIdx in range(n):
                    for colIdx in range(n):
                        resString += board[rowIdx][colIdx]
                
                if resString not in seenBoards:
                    seenBoards.add(resString)
                
                
            for c in range(n):
                pos = r + c
                neg = r - c
                if c not in col and pos not in posDiag and neg not in negDiag:
                    board[r][c] = "Q"
                    col.add(c)
                    posDiag.add(pos)
                    negDiag.add(neg)

                    dfs(r + 1)

                    col.remove(c)
                    posDiag.remove(pos)
                    negDiag.remove(neg)
                    board[r][c] = "."

                    
        dfs(0)
        return len(seenBoards)
            