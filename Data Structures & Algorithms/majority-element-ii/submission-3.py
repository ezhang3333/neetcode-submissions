class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        unique = set()
        threshold = len(nums) // 3
        count = {}

        for num in nums:
            if num in count:
                count[num] +=1
            else:
                count[num] = 1
            
            if count[num] > threshold:
                unique.add(num)
            
        return [val for val in unique]