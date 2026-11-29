class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        minCount = 2**31 -1
        cache = {} # amount : minCount

        def dfs(amt, currCount):
            nonlocal minCount

            if amt == 0:
                minCount = min(minCount, currCount)
                return 0
            
            if currCount >= minCount:
                return

            if amt in cache and cache[amt] <= currCount:
                return

            cache[amt] = currCount            
            
            for coin in coins:
                rem = amt - coin

                if rem >= 0:
                    dfs(rem, currCount + 1)
            
        
        dfs(amount, 0)
        return minCount if minCount != 2**31 - 1 else -1