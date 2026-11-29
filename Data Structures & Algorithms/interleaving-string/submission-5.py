class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        lenS1 = len(s1)
        lenS2 = len(s2)

        if lenS1 + lenS2 > len(s3):
            return False
        
        cache = {}

        def dfs(one, two):
            three = one + two
            if three == len(s3):
                return True
            
            if (one, two) in cache:
                return cache[(one, two)]
            
            result = False
            
            if one < lenS1 and s1[one] == s3[three]:
                result = dfs(one + 1, two)
            if two < lenS2 and s2[two] == s3[three]:
                result = result or dfs(one, two + 1)

            cache[(one, two)] = result
            return cache[(one, two)]
        
        return dfs(0, 0)
