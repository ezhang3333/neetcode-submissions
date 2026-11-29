class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # n = len(nums)
        
        # maxCache = [0] * n
        # minCache = [0] * n

        # maxCache[0] = nums[0]
        # minCache[0] = nums[0]

        # for i in range(1, n):
        #     val = nums[i]
        #     minVal = minCache[i - 1] * val
        #     maxVal = maxCache[i - 1] * val

        #     minCache[i] = min(minVal, val, maxVal)
        #     maxCache[i] = max(minVal, val, maxVal)

        # return max(maxCache)

        n = len(nums)
        maxRes = nums[0]
        prevMin, prevMax = nums[0], nums[0]

        for i in range(1, n):
            val = nums[i]

            temp = prevMin
            prevMin = min(val, val * temp, val * prevMax)
            prevMax = max(val, val * temp, val * prevMax)

            maxRes = max(maxRes, prevMax)
        
        return maxRes

# Space Complexity = n + n = O(n)
# Runtime Complexity = O(n)