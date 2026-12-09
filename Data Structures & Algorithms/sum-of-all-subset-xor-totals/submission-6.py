class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        if nums is None:
            return 0
        cache = {}

        def backtrack(i, val):
            if i == len(nums):
                return val
            
            if (i, val) in cache:
                return cache[(i, val)]
            
            exclude = backtrack(i + 1, val)
            include= backtrack(i + 1, val ^ nums[i])
            
            cache[(i, val)] = exclude + include
            return cache[(i, val)]
        
        return backtrack(0, 0)
