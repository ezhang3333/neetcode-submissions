from collections import defaultdict

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        valueToIndex = defaultdict(int)
        for index, num in enumerate(numbers):
            if num not in valueToIndex.keys():
                valueToIndex[num] = index + 1
        
        for index, num in enumerate(numbers):
            complement = target - num
            if complement in valueToIndex.keys() and (index + 1) != valueToIndex[complement]:
                smallerIndex = min(index + 1, valueToIndex[complement])
                largerIndex = max(index + 1, valueToIndex[complement])
                return [smallerIndex, largerIndex]
        
        return []
