class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nDays = len(prices)
        # (day, stockOwned) -> maxValue
        cache = {}

        def dfs(day, stockOwned : bool) -> int:
            if day >= nDays:
                return 0
            
            if (day, stockOwned) in cache:
                return cache[(day, stockOwned)]

            if stockOwned == False:
                # you can buy stock
                # you can just do nothing
                doNothing = dfs(day + 1, False)
                buyStock = -prices[day] + dfs(day + 1, True)
                cache[(day, stockOwned)] = max(doNothing, buyStock)
            else:
                # you are holding stock:
                # you can hold
                # you can sell
                sell = prices[day] + dfs(day + 2, False)
                hold = dfs(day + 1, True)
                cache[(day, stockOwned)] = max(sell, hold)

            return cache[(day, stockOwned)]

        return dfs(0, False)