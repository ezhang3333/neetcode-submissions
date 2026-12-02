import random
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        
        randomIdx = random.randint(0, len(nums) - 1)
        pivot = nums[randomIdx]
        less, equal, greater = [], [], []

        for i in range(len(nums)):
            if nums[i] < pivot:
                less.append(nums[i])
            elif nums[i] == pivot:
                equal.append(nums[i])
            else:
                greater.append(nums[i])
        
        return self.sortArray(less) + equal + self.sortArray(greater)