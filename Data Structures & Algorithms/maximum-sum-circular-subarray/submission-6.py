class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        totalMax, totalMin = nums[0], nums[0]
        currMax, currMin = 0, 0
        sum = 0

        for num in nums:
            currMax = max(currMax + num, num)
            currMin = min(currMin + num, num)

            sum += num

            totalMax = max(totalMax, currMax)
            totalMin = min(totalMin, currMin)

        if totalMax > 0:
            return max(totalMax, sum - totalMin)
        else:
            return totalMax