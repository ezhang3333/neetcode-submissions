class Solution:
    def integerBreak(self, n: int) -> int:
        cache = {}

        def dp(rem):
            if rem == 0 or rem == 1:
                return 1

            if rem in cache:
                return cache[rem]

            maxProd = 0

            for i in range(1, rem if rem == n else rem + 1):
                maxProd = max(maxProd, i * dp(rem - i))

            cache[rem] = maxProd
            return maxProd

        return dp(n)