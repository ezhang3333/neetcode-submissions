class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference = {} # value -> index
        for index, val in enumerate(nums):
            if target - val in difference.keys():
                return [difference[target - val], index]
            difference[val] = index
        
        return [0,0]
