class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):
            if i == len(nums) - 1:
                return nums[i]
            
            if i in cache:
                return cache[i]

            
            cache[i] = max(nums[i], nums[i] + dfs(i + 1))
            return cache[i]

        return max(dfs(i) for i in range(len(nums)))