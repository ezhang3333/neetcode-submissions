class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1        
        while left < right:
            midPoint = (left + right) // 2

            if nums[midPoint] > nums[right]:
                left = midPoint + 1
            else:
                right = midPoint
        
        return nums[left]
            
