class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        len1 = len(text1)
        len2 = len(text2)
        cache = [[-1] * len2 for _ in range(len1)]

        def dfs(i, j) -> int:
            if i == len1 or j == len2:
                return 0
            
            if cache[i][j] != -1:
                return cache[i][j]

            if text1[i] == text2[j]:
                cache[i][j] = 1 + dfs(i + 1, j + 1)
            else:
                cache[i][j] = max(dfs(i + 1, j), dfs(i, j + 1))
                
            return cache[i][j]

        return dfs(0, 0)