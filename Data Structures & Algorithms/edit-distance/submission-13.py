class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if word1 == word2:
            return 0

        oneL, twoL = len(word1), len(word2)
        cache = [[-1] * twoL for _ in range(oneL)]

        # minimum number of operations to make word1 == word2
        # from word1[one:] and word2[two:]
        def dfs(one, two):
            if two == twoL:
                return oneL - one
            if one == oneL:
                return twoL - two

            if cache[one][two] != -1:
                return cache[one][two]
            
            val = 2**31 - 1
            if word1[one] == word2[two]:
                val = min(val, dfs(one + 1, two + 1))
            else:
                val = min(
                    # delete word1 char
                    # replace word1 char with word2 char
                    # insert word2 char
                    1 + dfs(one + 1, two),
                    1 + dfs(one + 1, two + 1),
                    1 + dfs(one, two + 1)
                )
            
            cache[one][two] = val
            return cache[one][two]
        
        return dfs(0, 0)