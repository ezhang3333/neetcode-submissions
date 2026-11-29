class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        nDays = len(prices)
        # (day, stockOwned) -> maxValue
        cache = {}

        def dfs(day, stockOwned) -> int:
            if day == nDays:
                return 0
            
            if (day, stockOwned) in cache:
                return cache[(day, stockOwned)]

            if stockOwned == -1:
                # you can buy stock
                # you can just do nothing
                cache[(day, stockOwned)] = max(dfs(day + 1, day), dfs(day + 1, -1))
            else:
                # you are holding stock:
                # you can hold
                # you can sell
                if day < nDays - 2:
                    sell = prices[day] - prices[stockOwned] + dfs(day + 2, -1)
                else:
                    sell = prices[day] - prices[stockOwned]
                hold = dfs(day + 1, stockOwned)

                cache[(day, stockOwned)] = max(sell, hold)

            return cache[(day, stockOwned)]

        return dfs(0, -1)