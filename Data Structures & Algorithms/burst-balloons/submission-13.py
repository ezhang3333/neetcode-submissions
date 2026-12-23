class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        cache = {}

        def dfs(arr):
            if len(arr) == 0:
                return 0

            if (tuple(arr)) in cache:
                return cache[(tuple(arr))]            

            maxVal = 0
            for i in range(len(arr)):
                before = arr[i - 1] if i > 0 else 1
                current = arr[i]
                after = arr[i + 1] if i < len(arr) - 1 else 1
                maxVal = max(maxVal, dfs(arr[:i] + arr[i + 1:]) + (before * current * after))
            
            cache[(tuple(arr))] = maxVal
            return cache[(tuple(arr))]

        return dfs(nums)