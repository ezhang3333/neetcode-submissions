class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        numStairs = len(cost)
        cache = [-1] * numStairs

        def dfs(i):
            if i >= len(cost):
                return 0
            
            if cache[i] != - 1:
                return cache[i]

            cache[i] = min(dfs(i + 1) + cost[i], dfs(i + 2) + cost[i])
            return cache[i]
        
        return min(dfs(0), dfs(1))