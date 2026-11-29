class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        
        maxCache = [0] * n
        minCache = [0] * n

        maxCache[0] = nums[0]
        minCache[0] = nums[0]

        for i in range(1, n):
            val = nums[i]
            minVal = minCache[i - 1] * val
            maxVal = maxCache[i - 1] * val

            minCache[i] = min(minVal, val, maxVal)
            maxCache[i] = max(minVal, val, maxVal)

        return max(maxCache)