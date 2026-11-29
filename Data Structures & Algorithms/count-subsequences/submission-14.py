class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        sL = len(s)
        tL = len(t)
        cache = [[-1] * (tL) for _ in range(sL)]

        # number of distinct subsequences of s[sIdx:] that are equal to t[tIdx:]
        def dfs(sIdx, tIdx):
            if tIdx == tL:
                return 1
            if sIdx == sL:
                return 0
            
            if cache[sIdx][tIdx] != -1:
                return cache[sIdx][tIdx]
            
            result = 0
            if s[sIdx] == t[tIdx]:
                # choices:
                #   increment tIdx and increment sIdx
                #   dont increment tIdx and increment sIdx
                result += dfs(sIdx + 1, tIdx + 1)
        
            result += dfs(sIdx + 1, tIdx)
            
            cache[sIdx][tIdx] = max(cache[sIdx][tIdx], result)
            return cache[sIdx][tIdx]

        return dfs(0, 0)