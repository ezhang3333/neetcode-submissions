class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] < nums[-1]:
            return nums[0]

        left, right = 0, len(nums) - 1        

        while left < right:
            midPoint = (left + right) // 2

            leftVal = nums[left - 1]
            rightVal = nums[right - 1]
            midVal = nums[midPoint]

            if midVal <= leftVal:
                right = midPoint
            else:
                left = midPoint + 1
        
        return nums[left]
            
