class Solution:
    def trap(self, height: List[int]) -> int:
        maxArea = 0
        left, right = 0, len(height) - 1
        leftMax = height[left]
        rightMax = height[right]

        while left < right:
            if leftMax < rightMax:
                left += 1
                leftMax = max(leftMax, height[left])
                maxArea += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                maxArea += rightMax - height[right]
        
        return maxArea
