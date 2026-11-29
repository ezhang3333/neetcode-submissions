class Solution:
    def maxArea(self, heights: List[int]) -> int:
        currMax = 0
        left, right = 0, len(heights) - 1

        while left < right:
            lowestHeight = min(heights[left], heights[right])
            area = (right - left) * lowestHeight
            currMax = max(currMax, area)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        
        return currMax