class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(i, newTarget):
            if newTarget == 0:
                result.append(subset.copy())
                return
            
            if newTarget < 0 or i == len(nums):
                return
            
            val = nums[i]

            subset.append(val)
            backtrack(i, newTarget - val)

            subset.pop()
            backtrack(i + 1, newTarget)
        
        backtrack(0, target)
        return result
