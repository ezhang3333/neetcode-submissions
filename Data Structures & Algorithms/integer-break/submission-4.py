class Solution:
    def integerBreak(self, n: int) -> int:
        cache = {}

        def dp(rem, currProd):
            if rem == 0 or rem == 1:
                return currProd

            if rem in cache and cache[rem] >= currProd:
                return 0

            cache[rem] = currProd
            maxProd = 0

            for i in range(1, rem if rem == n else rem + 1):
                maxProd = max(maxProd, dp(rem - i, currProd * i))

            return maxProd

        return dp(n, 1)