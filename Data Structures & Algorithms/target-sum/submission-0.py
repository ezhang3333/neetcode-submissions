class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}

        # i = index in nums
        # amt = amount at the current index based on the operations we have chosen
        def dfs(i, amt):
            if i == len(nums):
                if amt == target:
                    return 1
                else:
                    return 0
            
            if (i, amt) in cache:
                return cache[(i, amt)]
            
            cache[(i, amt)] = dfs(i + 1, amt + nums[i]) + dfs(i + 1, amt - nums[i])
            return cache[(i, amt)]
        
        return dfs(0, 0)
