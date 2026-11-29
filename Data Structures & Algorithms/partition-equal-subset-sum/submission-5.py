class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False

        n = len(nums)
        
        cache = {}

        def dfs(i, currSum):
            if i == n:
                return False
            if currSum == total // 2:
                return True
            
            val = nums[i]
            return dfs(i + 1, currSum + val) or dfs(i + 1, currSum)

        return dfs(0, 0)
