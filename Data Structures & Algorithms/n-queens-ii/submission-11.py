class Solution:
    def totalNQueens(self, n: int) -> int:
        col = set()
        posDiag = set()
        negDiag = set()
        ct = 0

        def dfs(r):
            nonlocal ct
            if r == n:
                ct += 1
                return
                
            for c in range(n):
                pos = r + c
                neg = r - c
                if c not in col and pos not in posDiag and neg not in negDiag:
                    col.add(c)
                    posDiag.add(pos)
                    negDiag.add(neg)

                    dfs(r + 1)

                    col.remove(c)
                    posDiag.remove(pos)
                    negDiag.remove(neg)

                    
        dfs(0)
        return ct
            