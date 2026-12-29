class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        LEN = len(s)
        cache = {}
        wordSet = set(dictionary)

        def dp(left, right):
            if left > right:
                return 0

            if (left, right) in cache:
                return cache[(left, right)]

            minVal = right - left + 1
            minVal = min(minVal, 1 + dp(left + 1, right))

            for i in range(left + 1, right + 2):
                if s[left: i] in wordSet:
                    minVal = min(minVal, dp(i, right))

            cache[(left, right)] = minVal
            return cache[(left, right)]

        return dp(0, LEN - 1)