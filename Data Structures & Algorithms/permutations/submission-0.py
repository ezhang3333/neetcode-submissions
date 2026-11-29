class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        permutation = []
        used = [False] * len(nums)

        def backtrack():
            if len(permutation) == len(nums):
                result.append(permutation.copy())
                return

            for j in range(len(nums)):
                if used[j]:
                    continue
                
                permutation.append(nums[j])
                used[j] = True
                
                backtrack()

                permutation.pop()
                used[j] = False
            
        backtrack()
        return result
        