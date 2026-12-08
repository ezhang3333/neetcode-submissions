class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]
        res = []

        col = set()
        posDiag = set() # r + c
        negDiag = set() # r - c

        def backtrack(r):
            if r == n:
                res.append(["".join(board[i]) for i in range(n)])
                return

            for c in range(n):
                if c not in col and (r + c) not in posDiag and (r - c) not in negDiag:
                    col.add(c)
                    posDiag.add(r + c)
                    negDiag.add(r - c)
                    board[r][c] = "Q"

                    backtrack(r + 1)

                    board[r][c] = "."
                    negDiag.remove(r - c)
                    posDiag.remove(r + c)
                    col.remove(c)
            
        
        backtrack(0)
        return res
