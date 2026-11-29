class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        result = []
        subset = []

        def backtrack(i):
            if i > len(nums):
                return
            if i == len(nums):
                result.append(subset.copy())
                return

            # include this number and then backtrack
            subset.append(nums[i])
            backtrack(i + 1)

            # pop number and skip duplicates
            subset.pop()
            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
            backtrack(i + 1)

        backtrack(0)
        return result