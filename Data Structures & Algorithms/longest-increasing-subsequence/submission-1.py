class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)

        for i in range(1, len(nums) + 1):
            maxPrev = 1
            for j in range(i - 1):
                if nums[i - 1] > nums[j]:
                    maxPrev = max(maxPrev, dp[j + 1] + 1)

            dp[i] = maxPrev
        
        return max(dp)