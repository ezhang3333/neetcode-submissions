class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(i):
            if i == len(nums):
                result.append(subset.copy())
                return
            
            val = nums[i]
            subset.append(val)
            backtrack(i + 1)
            subset.pop()
            backtrack(i + 1)

            return subset
        
        backtrack(0)
        return result
        