class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        cache = {}
        LEN = len(stones)

        def dp(i, sum):
            if i == LEN:
                return sum
            
            if (i, sum) in cache:
                return cache[(i,sum)]
            
            add = sum + stones[i]
            minus = abs(sum - stones[i])

            cache[(i, sum)] = min(dp(i + 1, add), dp(i + 1, minus))
            return cache[(i, sum)]
        
        return dp(0, 0)