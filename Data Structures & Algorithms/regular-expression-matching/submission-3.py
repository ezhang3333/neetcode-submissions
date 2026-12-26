class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}

        def dp(i, j):
            if j == len(p):
                return i == len(s)
            
            if (i, j) in cache:
                return cache[(i, j)]

            singleMatch = i < len(s) and (p[j] == "." or s[i] == p[j])

            if j + 1 < len(p) and p[j + 1] == "*":
                cache[(i, j)] = (dp(i, j + 2) or (singleMatch and dp(i + 1, j)))
            else:
                cache[(i, j)] = singleMatch and dp(i + 1, j + 1)
            
            return cache[(i, j)]
        
        return dp(0, 0)
            