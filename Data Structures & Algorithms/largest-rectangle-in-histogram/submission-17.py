class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        if not heights:
            return 0

        stack = [(heights[0], 0)]
        maxArea = heights[0]

        for i in range(1, len(heights)):
            start = i

            while stack and stack[-1][0] > heights[i]:
                height, idx = stack.pop()
                maxArea = max(maxArea, height * (i - idx))
                start = idx
        
            stack.append((heights[i], start))
        
        for height, index in stack:
            maxArea = max(maxArea, height * (len(heights) - index))
        
        return maxArea